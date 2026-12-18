"""Behave hooks: browser lifecycle, shared pre-login and per-scenario reset.

The run logs in once in `before_all` and every scenario then starts from a
known-good home page. `before_scenario` is responsible for making that true
again after whatever the previous scenario left behind - an open modal, a
stray tab, a logged-out session or even a crashed browser tab.
"""

import json
import os
import re

from playwright.sync_api import sync_playwright

from locators.student_locators.login_locators import LoginLocators
from pages.base_page import BasePage
from pages.login_page import LoginPage
from utils.config import Config
from utils.helpers import attach_screenshot
from utils.logger import log

ACCOUNTS_MENU = "//button[@aria-label='Accounts menu']"

# The "Help us personalize your journey" modal re-appears on every dashboard
# load and overlays the header, intercepting the next scenario's first click.
PERSONALIZE_POPUP = (
    "//*[contains(normalize-space(),'personalize your journey') "
    "or contains(normalize-space(),'personalise your journey')]"
)
PERSONALIZE_POPUP_CLOSE = [
    "//div[contains(@class,'ant-modal')]//button[contains(@class,'ant-modal-close')]",
    "//button[normalize-space()='Skip' or normalize-space()='Maybe Later' "
    "or normalize-space()='Close' or normalize-space()='No, Thanks']",
]
LOGGED_OUT_URL_MARKERS = ("login", "/guest", "sign-in", "signin")

BROWSER_ARGS = [
    "--start-maximized",
    "--use-fake-ui-for-media-stream",      # auto-deny the camera/mic prompt
    "--use-fake-device-for-media-stream",  # use a fake device instead of prompting
]


# The app looks up the visitor's country on ipapi.co, which rate limits (429)
# repeated automation runs, so the test browser answers the lookup itself.
GEO_LOOKUP_URL = "**://ipapi.co/**"
GEO_LOOKUP_RESPONSE = {
    "country": "IN",
    "country_code": "IN",
    "country_name": "India",
    "country_calling_code": "+91",
    "currency": "INR",
    "timezone": "Asia/Kolkata",
}


# ----------------------------------------------------------------------------
# Helpers
# ----------------------------------------------------------------------------
def _page(context):
    """A BasePage bound to the current tab, for the shared UI helpers."""
    return BasePage(context.page)


def _is_newuser_only_run(context):
    """True when every requested feature path is a new-user feature.

    Those features register a brand-new account through a manual email/OTP
    flow, so they must not go through the shared persona pre-login (which
    assumes an existing, already-verified account).
    """
    paths = [re.split(r":\d+$", str(p))[0] for p in (getattr(context.config, "paths", None) or [])]
    return bool(paths) and all(
        "newuser" in os.path.basename(p).lower()
        or os.path.basename(p).lower() in (
            "student_ca.feature",
            "student_hps.feature",
            "student_b2c&try_selfserve.feature",
            "student_ai_planbuilder.feature",
        )
        for p in paths
    )


def _is_student_ca_newuser_run(context):
    """True when the requested run is the CA feature's self-registration flow."""
    paths = getattr(context.config, "paths", None) or []
    return bool(paths) and all(
        os.path.basename(path).lower() == "student_ca.feature" for path in paths
    )


def _new_browser_context(context):
    """A browser context with every permission denied and no fixed viewport."""
    browser_context = context.browser.new_context(no_viewport=True, permissions=[])
    browser_context.route(GEO_LOOKUP_URL, lambda route: route.fulfill(
        status=200, content_type="application/json",
        headers={"Access-Control-Allow-Origin": "*"},
        body=json.dumps(GEO_LOOKUP_RESPONSE)))
    return browser_context


def _start_tracing(context):
    """Start a Playwright trace for this scenario when TRACE_ON is set."""
    context.trace_enabled = False
    if not Config.TRACE_ON:
        return
    try:
        context.context.tracing.start(screenshots=True, snapshots=True, sources=True)
        context.trace_enabled = True
    except Exception as error:
        log.warning("Could not start tracing: %s", error)


def _apply_feature_report_account(context):
    feature_path = getattr(getattr(context, "feature", None), "filename", "")
    if not feature_path:
        return
    feature_key = os.path.normcase(os.path.abspath(feature_path))
    accounts = context.config.userdata.get("executive_report_test_accounts", {})
    masked_email = accounts.get(feature_key)
    if masked_email:
        import allure
        allure.dynamic.label("test_account", masked_email)


def _login(context, persona):
    """Run the login flow for `persona` and confirm it left the login page."""
    username, password = Config.get_credentials(persona)

    if persona == "student":
        login_page = LoginPage(context.page)
    else:
        from pages.common_pages.common_login_page import CommonLoginPage
        from locators.common_locators.common_login_locators import CommonLoginLocators

        login_page = CommonLoginPage(context.page, login_locators=CommonLoginLocators)

    login_page.open(Config.BASE_URL, wait_until="commit")
    login_page.dismiss_popup_if_present()
    login_page.click_get_started()
    login_page.click_continue_with_email()
    login_page.login(username, password)

    if persona == "student":
        login_page.wait_for_home_page()
    else:
        context.page.wait_for_load_state("networkidle", timeout=15000)
        context.page.wait_for_function(
            "() => !window.location.href.includes('login')", timeout=20000)


def _ensure_live_page(context):
    """Guarantee `context.page` points at a usable tab.

    A scenario can crash the Chromium tab (or the whole browser context). Every
    later scenario would then fail with "Target page, context or browser has
    been closed", so the tab - and if needed the context - is rebuilt here so a
    single crash does not cascade through the rest of the run.
    """
    try:
        if getattr(context, "page", None) is not None and not context.page.is_closed():
            return True
    except Exception as error:
        log.debug("Could not inspect the current page, assuming it is dead: %s", error)

    try:
        context.page = context.context.new_page()
        return True
    except Exception as error:
        log.debug("Could not open a new page in the existing context: %s", error)

    try:
        context.context = _new_browser_context(context)
        context.page = context.context.new_page()
        return True
    except Exception as error:
        log.error("Could not recreate a live page after a crash: %s", error)
        return False


def _page_is_dead(context):
    try:
        return getattr(context, "page", None) is None or context.page.is_closed()
    except Exception:
        return True


def _re_login(context):
    """Log in again after a session loss (logout step) or a tab crash."""
    persona = getattr(context, "persona", Config.DEFAULT_PERSONA)
    if not _ensure_live_page(context):
        log.error("Re-login aborted: no live page/browser available")
        return

    page = _page(context)
    try:
        LoginPage(context.page).open(Config.BASE_URL)
        LoginPage(context.page).dismiss_popup_if_present()

        # When the session is still valid the guest URL redirects straight to
        # the dashboard and there is no "Get Started" button - so treat a
        # missing button as "already logged in" instead of waiting it out.
        if not page.is_visible(LoginLocators.GET_STARTED_BUTTON, timeout=5000):
            log.info("Session still authenticated (persona=%s) - skipping full re-login", persona)
            return

        _login(context, persona)
        log.info("Re-login successful (persona=%s)", persona)
    except Exception as error:
        log.error("Re-login failed: %s", error)


def _dismiss_personalize_popup(context):
    """Close the personalize-journey modal. True when it is gone afterwards."""
    page = _page(context)
    if not page.is_visible(PERSONALIZE_POPUP, timeout=1000):
        return True
    page.click_first_visible(PERSONALIZE_POPUP_CLOSE, "personalize-journey popup", timeout=1500)
    page.pause(500)
    return not page.is_visible(PERSONALIZE_POPUP, timeout=1000)


def _student_go_home(context):
    """Return the student to the home dashboard in the SAME tab - no re-login.

    The student scenarios keep a valid session between scenarios, so logging in
    again is both unnecessary and flaky. Navigating to the stored dashboard URL
    lands on home reliably; the header check afterwards makes sure no leftover
    modal or half-loaded SPA view is covering the Accounts menu, which would
    otherwise turn one broken scenario into a run of "menu not clickable"
    failures.
    """
    from pages.student_persona.student_persona_page import StudentPersonaPage

    page = _page(context)
    url = StudentPersonaPage.shared_dashboard_url
    if not url:
        base = Config.BASE_URL or ""
        # BASE_URL is the /guest landing; the authenticated dashboard is /home.
        url = base.replace("/guest", "/home") if "/guest" in base else base

    # A previous scenario can leave a stray tab open (courses/pitch/certificate
    # open in one), which would make the next scenario act on a background page.
    page.close_extra_tabs()

    for _ in range(2):
        try:
            page.open_url(url)
        except Exception as error:
            log.warning("Could not navigate to the student home page: %s", error)
            break
        page.pause(1000)
        page.press_escape()
        popup_cleared = _dismiss_personalize_popup(context)
        if popup_cleared and page.is_visible(ACCOUNTS_MENU, timeout=8000):
            return
        # Retry: a fresh navigation also clears a stuck popup.

    log.warning("Student home header not reachable after reload - re-logging in")
    _re_login(context)


LOGOUT_MENU_ITEM = (
    "(//div[contains(@class,'ant-dropdown') and not(contains(@class,'ant-dropdown-hidden'))]"
    "//*[self::p or self::h1 or self::span or self::a or self::button][normalize-space()='Logout'])[last()]"
)
LOGOUT_FALLBACK_ITEM = (
    "(//*[self::p or self::h1 or self::span or self::a or self::button]"
    "[normalize-space()='Logout' or normalize-space()='Log out'])[last()]"
)


def _is_logged_out(context):
    page = _page(context)
    url = page.current_url().lower()
    if any(marker in url for marker in LOGGED_OUT_URL_MARKERS):
        return True
    return page.is_visible(LoginLocators.GET_STARTED_BUTTON, timeout=1500)


def _logout(context):
    """Log out at the end of the run (one run = one feature in a matrix run).

    Best effort: a feature may already have logged out on its own (the CA
    feature ends with a logout step), and a logout problem must never turn a
    passed run into a failed one - it is only logged.
    """
    if _page_is_dead(context):
        return
    page = _page(context)
    try:
        page.press_escape()
        page.close_extra_tabs()
        if _is_logged_out(context):
            log.info("Already logged out at the end of the run")
            return
        if not page.is_visible(ACCOUNTS_MENU, timeout=3000):
            # Leave whatever sub-view the last scenario ended on.
            from pages.student_persona.student_persona_page import StudentPersonaPage
            StudentPersonaPage(context.page).open_dashboard()
            _dismiss_personalize_popup(context)
        page.click(ACCOUNTS_MENU, "Accounts menu", timeout=10000, force=True)
        if not page.click_first_visible([LOGOUT_MENU_ITEM, LOGOUT_FALLBACK_ITEM],
                                        "Logout", timeout=5000):
            log.warning("Logout option not found - the browser is closed without logging out")
            return
        context.page.wait_for_function(
            "markers => markers.some(m => window.location.href.toLowerCase().includes(m))",
            arg=list(LOGGED_OUT_URL_MARKERS), timeout=15000)
        log.info("Logged out at the end of the run (persona=%s)",
                 getattr(context, "persona", ""))
    except Exception as error:
        log.warning("Logout at the end of the run did not complete: %s", error)


def _other_persona_go_home(context):
    """Home reset + re-login recovery for the faculty/RM-style personas."""
    page = _page(context)
    if any(marker in page.current_url() for marker in LOGGED_OUT_URL_MARKERS):
        _re_login(context)
        return

    page.click_first_visible([LoginLocators.HOME_BUTTON], "Home menu", timeout=8000)
    page.wait_for_load("domcontentloaded", timeout=10000)

    # A scenario that died deep in a sub-view can leave the Home button
    # unreachable, so confirm the Accounts menu entry point is really there.
    if not page.is_visible(ACCOUNTS_MENU, timeout=8000):
        _re_login(context)


# ----------------------------------------------------------------------------
# Behave hooks
# ----------------------------------------------------------------------------
def before_all(context):
    """Launch the browser and log in once for the whole run."""
    # allure-behave drops allure.dynamic.label; this makes the per-feature
    # test_account label (entered email) reach the results files.
    from utils.allure_labels import register_dynamic_labels
    register_dynamic_labels()
    context.persona = Config.get_persona()
    context.skip_shared_login = _is_newuser_only_run(context)
    context.student_ca_newuser_run = _is_student_ca_newuser_run(context)

    context.playwright = sync_playwright().start()
    context.browser = context.playwright.chromium.launch(
        headless=Config.HEADLESS, slow_mo=Config.SLOW_MO, args=BROWSER_ARGS)
    context.context = _new_browser_context(context)
    context.page = context.context.new_page()

    if context.skip_shared_login:
        log.info("New-user-only run detected - skipping the shared persona pre-login "
                 "(this feature registers its own account via a manual email/OTP flow)")
        return

    _login(context, context.persona)
    log.info("Login completed for persona '%s' - ready to run scenarios", context.persona)


def before_feature(context, feature):
    """Start every feature with clean new-user page-object state.

    The new-user page objects keep state on the class (course URL, activity
    frames, active-flow flags) because Behave discards `context` attributes
    between scenarios - that is what lets one registration journey span several
    scenarios. Resetting per feature stops one feature leaking into the next.
    """
    for module_name, class_name in (
        ("pages.Newuser.new_user_page", "NewUserPage"),
        ("pages.Newuser.business_planner_page", "BusinessPlannerPage"),
        ("pages.Newuser.think_activity_page", "ThinkActivityPage"),
        ("pages.Newuser.try_activity_page", "TryActivityPage"),
    ):
        try:
            module = __import__(module_name, fromlist=[class_name])
            getattr(module, class_name).reset_shared_state()
        except Exception as error:
            log.debug("Could not reset %s state: %s", class_name, error)


def before_scenario(context, scenario):
    """Put the browser back on a usable home page, then start tracing."""
    _apply_feature_report_account(context)
    # New-user runs drive navigation from scratch in their own Given step.
    # Their page-object state must survive scenario boundaries, so it is reset
    # per feature (see before_feature) rather than here.
    if getattr(context, "skip_shared_login", False):
        if getattr(context, "student_ca_newuser_run", False):
            page = _page(context)
            # Behave clears scenario-scoped context values between scenarios.
            # Keep the post-passions character popup on the Career Advisor page
            # instead of sending the next setup scenario back to the dashboard.
            if "/career-advisor/" in page.current_url():
                _start_tracing(context)
                return
            ca_url = getattr(context, "student_ca_url", None)
            if getattr(context, "student_ca_flow_started", False):
                if ca_url and "/career-advisor/" not in page.current_url():
                    page.open_url(ca_url)
                    page.wait_for_load("domcontentloaded", timeout=15000)
                page.press_escape()
            elif page.is_visible(ACCOUNTS_MENU, timeout=1000):
                _student_go_home(context)
        _start_tracing(context)
        return

    # A previous scenario may have crashed the tab; rebuild and re-login so the
    # rest of the run is not lost. A fresh login already lands on home.
    if _page_is_dead(context):
        if _ensure_live_page(context):
            _re_login(context)
        _start_tracing(context)
        return

    _page(context).press_escape()
    if getattr(context, "persona", Config.DEFAULT_PERSONA) == "student":
        _student_go_home(context)
    else:
        _other_persona_go_home(context)

    _start_tracing(context)


def after_step(context, step):
    """On failure, attach a screenshot and the URL so the report is diagnosable."""
    if step.status != "failed":
        return
    try:
        page = getattr(context, "page", None)
        if page is not None and not page.is_closed():
            attach_screenshot(page, f"FAILURE: {step.name}", dedupe=False)
            log.error("Step '%s' failed at URL: %s", step.name, page.url)
    except Exception as error:
        log.error("Could not capture failure screenshot: %s", error)


def after_scenario(context, scenario):
    """Save this scenario's Playwright trace, when tracing is on."""
    if not getattr(context, "trace_enabled", False):
        return
    try:
        traces_dir = os.path.join(os.getcwd(), "reports", "traces")
        os.makedirs(traces_dir, exist_ok=True)
        safe_name = "".join(
            char if char.isalnum() or char in (" ", "-", "_") else "_"
            for char in scenario.name
        ).strip().replace(" ", "_")
        context.context.tracing.stop(path=os.path.join(traces_dir, f"{safe_name}.zip"))
    except Exception as error:
        log.warning("Could not save the scenario trace: %s", error)


def after_all(context):
    """Log out, then close the browser once every scenario has run."""
    _logout(context)
    for closer in ("context", "browser", "playwright"):
        target = getattr(context, closer, None)
        if target is None:
            continue
        try:
            target.stop() if closer == "playwright" else target.close()
        except Exception as error:
            log.debug("Could not close %s: %s", closer, error)
