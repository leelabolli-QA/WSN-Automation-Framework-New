import re
import time
from pathlib import Path

from locators.new_user_locators.student_HPS_locators import StudentHPSLocators
from pages.base_page import BasePage
from utils.config import Config
from utils.logger import log

_UPPER = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
_LOWER = "abcdefghijklmnopqrstuvwxyz"
RESUME_FILE = Path(__file__).resolve().parents[2] / "files" / "Resume.pdf"

# Open (non-hidden) ant-design dropdown pieces.
_DROPDOWN = "//div[contains(@class,'ant-select-dropdown') and not(contains(@class,'ant-select-dropdown-hidden'))]"
DROPDOWN_OPTION = _DROPDOWN + "//div[contains(@class,'ant-select-item-option')]"
WORKTYPE_CARD = "//div[contains(@class,'job-personalization-industry-modal')]//div[@id='checkbox_option_card']"
WORKTYPE_MODAL_SAVE = "//button[contains(@class,'job-personalization-modal-save')]"
PROFILE_AVATAR = "//div[contains(@class,'profile_container')]"
PROFILE_MENU = ("//div[contains(@class,'ant-dropdown') and "
                "not(contains(@class,'ant-dropdown-hidden'))]//h1")
ACCOUNT_MENU_ITEM = "//p[contains(@class,'header-user-dropdown__item-label')]"
AVATAR_IMAGE = ("//img[contains(@class,'pro_avatar__avatar')] | "
                "//span[contains(@class,'ant-avatar-string')]")
ACCOUNTS_MENU_BUTTON = ("//button[@aria-label='Accounts menu'] | "
                        "//button[contains(@class,'header_profile_menu_trigger')]")
CONSENT_CARD = "//div[contains(@class,'recruiter-consent-card')]"
CONSENT_SECTIONS = {"terms and conditions", "terms & conditions"}
# The feature's section names differ from the headings the page renders.
SECTION_ALIASES = {
    "education details": "Educational Details",
    "work experience details": "Work Experience",
    "language proficiency details": "Language Proficiency",
    "resume details": "Resume & Personal Pitch",
}
JOB_CONNECT_TAB_ANY = "//button[contains(normalize-space(),'Connect Details')]"


def _lit(text):
    """XPath string literal that is safe for text containing quotes."""
    if "'" not in text:
        return f"'{text}'"
    if '"' not in text:
        return f'"{text}"'
    parts = text.split("'")
    return "concat(" + ", \"'\", ".join(f"'{p}'" for p in parts) + ")"


def _ci(text, exact=True):
    """Case-insensitive XPath condition on the element's normalized text."""
    norm = f"translate(normalize-space(.),'{_UPPER}','{_LOWER}')"
    value = _lit(" ".join(text.split()).lower())
    return f"{norm}={value}" if exact else f"contains({norm},{value})"


def parse_levels(text):
    """'Read,write, speak' / 'read , write only' -> ['Read', 'write', 'speak']."""
    return [part.strip() for part in re.split(r",|\band\b|\bonly\b", text) if part.strip()]


class StudentHPSPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.locators = StudentHPSLocators()
        self._section = None
        self._chooser = None
        self._selected_city = None
        self._added_companies = []

    # ----- generic helpers -------------------------------------------------
    def _first_visible(self, selector):
        return self.page.locator(selector).filter(visible=True).first

    def _click(self, selector, name, timeout=10000):
        target = self._first_visible(selector)
        try:
            target.wait_for(state="visible", timeout=timeout)
        except Exception:
            raise AssertionError(f"{name} not found: {selector}")
        try:
            target.scroll_into_view_if_needed(timeout=timeout)
            target.click(timeout=timeout)
        except Exception:
            try:
                target.click(timeout=timeout, force=True)
            except Exception:
                raise AssertionError(f"Unable to click {name}: {selector}")

    def _is_visible(self, selector, timeout=3000):
        try:
            self._first_visible(selector).wait_for(state="visible", timeout=timeout)
            return True
        except Exception:
            return False

    def _wait_any(self, selectors, timeout=10000):
        end = time.time() + timeout / 1000
        while time.time() < end:
            for selector in selectors:
                if self._is_visible(selector, timeout=300):
                    return selector
        return None

    def _fill(self, selector, text, name):
        target = self._first_visible(selector)
        try:
            target.wait_for(state="visible", timeout=10000)
        except Exception:
            raise AssertionError(f"{name} not found: {selector}")
        target.fill(text)

    # ----- section helpers -------------------------------------------------
    def _section_xpath(self, name):
        if name.strip().lower() in CONSENT_SECTIONS:
            return CONSENT_CARD
        names = {name, name.replace(" and ", " & ")}
        names.add(SECTION_ALIASES.get(name.strip().lower(), name))
        headings = " or ".join(_ci(n) for n in names)
        return ("//div[@class='student-profile-container']"
                "[.//*[self::h1 or self::h2 or self::h3 or self::h4 or self::h5 "
                f"or self::h6 or self::p or self::span][{headings}]]")

    def _scope(self):
        return self._section_xpath(self._section) if self._section else ""

    def _button_xpath(self, text, exact=True, scoped=True):
        scope = self._scope() if scoped else ""
        return f"{scope}//button[{_ci(text, exact)}]"

    def _click_button(self, text, exact=True, timeout=10000):
        """Click a button inside the active section, falling back to the page."""
        scoped = self._button_xpath(text, exact)
        if self._section and self._is_visible(scoped, timeout=1500):
            self._click(scoped, f"'{text}' button", timeout)
        else:
            self._click(self._button_xpath(text, exact, scoped=False), f"'{text}' button", timeout)

    def _wait_section(self, name, timeout=15000):
        selector = self._section_xpath(name)
        if not self._is_visible(selector, timeout=timeout):
            raise AssertionError(f"'{name}' section not visible: {selector}")

    def _assert_section_has(self, name, text, timeout=10000):
        selector = self._section_xpath(name)
        end = time.time() + timeout / 1000
        content = ""
        while time.time() < end:
            loc = self.page.locator(selector).first
            if loc.count():
                content = loc.inner_text()
                if text.lower() in content.lower():
                    return
            time.sleep(0.5)
        raise AssertionError(f"'{text}' not shown in '{name}' section. Section text: {content!r}")

    def _dropdown_selector(self, index):
        return f"({self._scope()}//div[contains(@class,'ant-select-selector')])[{index}]"

    def _pick_option(self, position=None, text=None):
        """Pick an option of the open dropdown by 1-based position, 'last', or text."""
        if text is not None:
            selector = f"{DROPDOWN_OPTION}[{_ci(text, exact=False)}]"
        elif position == "last":
            selector = f"({DROPDOWN_OPTION})[last()]"
        else:
            selector = f"({DROPDOWN_OPTION})[{position}]"
        self._click(selector, f"dropdown option {text or position}")

    # ----- navigation ------------------------------------------------------
    def _profile_opened(self, timeout=1500):
        return self._is_visible(JOB_CONNECT_TAB_ANY, timeout=timeout) or "profile" in self.page.url.lower()

    def open_profile_screen(self):
        """Open the profile page via the header avatar or the accounts menu.

        Depending on the build, the avatar either opens a dropdown holding
        'My Profile' or goes straight to the profile page, and the accounts
        menu can also list 'My Profile'. Every route is tried in turn.
        """
        my_profile = (f"({PROFILE_MENU}[{_ci('My Profile')}] | "
                      f"{ACCOUNT_MENU_ITEM}[{_ci('My Profile')}])")
        triggers = [PROFILE_AVATAR, AVATAR_IMAGE, self.locators.PROFILE_ICON, ACCOUNTS_MENU_BUTTON]
        self.page.wait_for_load_state("domcontentloaded")
        for _ in range(2):
            for trigger in triggers:
                if self._is_visible(my_profile, timeout=500):
                    self._click(my_profile, "My Profile menu item")
                    return
                if self._profile_opened(timeout=300):
                    return
                if not self._is_visible(trigger, timeout=3000):
                    continue
                self._click(trigger, "Profile icon")
                if self._is_visible(my_profile, timeout=2500):
                    self._click(my_profile, "My Profile menu item")
                    return
                if self._profile_opened():
                    return
        raise AssertionError(f"Unable to open the profile screen; current URL: {self.page.url}")

    def open_join_a_batch_section(self):
        self._click(self.locators.ACCOUNTS_ICON, "Accounts icon")
        self._click(self.locators.JOIN_A_BATCH_SECTION, "Join a batch section")

    def enroll_with_batch_key(self, batch_key):
        self._fill(self.locators.BATCH_KEY_INPUT_FIELD, batch_key, "Batch key input field")
        self._click(self.locators.ENROLL_BUTTON, "Enroll button")

    def refresh_screen(self):
        self.page.reload()
        self.page.wait_for_load_state("domcontentloaded")
        self.page.wait_for_load_state("networkidle")
        self._section = None

    def click_tab(self, tab_name):
        lowered = tab_name.lower()
        candidates = []
        if "job" in lowered and "connect" in lowered:
            candidates.append(self.locators.JOBS_CONNECT_DETAILS_TAB)
            names = ["Jobs Connect Details", "Job Connect Details"]
        else:
            names = [tab_name]
        candidates += [
            f"//*[self::button or self::h4 or self::div or self::span or self::a][{_ci(n)}]" for n in names
        ]
        found = self._wait_any(candidates, timeout=15000)
        if not found:
            raise AssertionError(f"'{tab_name}' tab not found")
        self._click(found, f"'{tab_name}' tab")
        self._section = None

    def validate_job_connect_section(self):
        assert self._wait_any(
            [self.locators.LOCATION_PREFERENCE_SECTION, self._section_xpath("Location Preference")],
            timeout=15000,
        ), "Job connect details section not visible"

    def validate_job_connect_editable(self):
        assert self._wait_any(
            [self._button_xpath("Complete this step", scoped=False), self._button_xpath("Edit", scoped=False)],
            timeout=10000,
        ), "No editable Job connect details section found"

    def _wait_for_manual_login(self):
        """When a scenario runs on its own, let the user sign in by hand."""
        accounts = ACCOUNTS_MENU_BUTTON
        if self._is_visible(accounts, timeout=3000):
            return
        if self.page.url in ("about:blank", "") or "/guest" in self.page.url:
            from pages.Newuser.new_user_page import NewUserPage
            login = NewUserPage(self.page)
            login.open_application(Config.BASE_URL)
            login.click_button_by_label("Continue with Email")
            login.enter_email_manually()
            if getattr(login, "_existing_user", False):
                return
            raise AssertionError("This email is not registered - run the registration scenario first")
        print("\nMANUAL ACTION REQUIRED: log in to the application in the browser "
              "(email, then password). The script continues once you are signed in.")
        end = time.time() + 300
        while time.time() < end:
            if self._is_visible(accounts, timeout=1000):
                return
            time.sleep(1)
        raise AssertionError("Login was not completed in time")

    def ensure_job_connect_screen(self):
        if self._is_visible("//div[@class='student-profile-container']", timeout=3000):
            return
        self._wait_for_manual_login()
        self.open_profile_screen()
        self.click_tab("Job connect Details")
        self.validate_job_connect_section()

    def open_section(self, name):
        """Make `name` the active section and click its 'Complete this step' button."""
        self._section = name
        self._wait_section(name)
        if name.strip().lower() in CONSENT_SECTIONS:
            # Terms live in the consent card at the top of the page; there is no step button.
            self._first_visible(CONSENT_CARD).scroll_into_view_if_needed()
            return
        button = self._button_xpath("Complete this step")
        edit = self._button_xpath("Edit")
        if self._is_visible(button, timeout=5000):
            self._click(button, f"'Complete this step' in {name}")
        elif self._is_visible(edit, timeout=1500):
            # Reused account: the section was completed in an earlier run.
            log.info("'%s' already completed - opening it with Edit", name)
            self._click(edit, f"Edit in {name}")
        else:
            log.warning("No 'Complete this step' button in '%s' - section may already be open", name)

    def scroll_up_and_open_section(self, name):
        self.page.evaluate("window.scrollTo(0, 0)")
        self.open_section(name)

    def edit_section(self, name):
        self._section = name
        self._wait_section(name)
        self._click(f"{self._section_xpath(name)}//button[{_ci('Edit')}]", f"Edit button in {name}")

    def validate_section_completed(self, section):
        """A completed section shows its Edit button instead of 'Complete this step'."""
        self._wait_section(section)
        edit = f"{self._section_xpath(section)}//button[{_ci('Edit')}]"
        assert self._is_visible(edit, timeout=10000), f"Edit button not visible in '{section}' section"

    # ----- buttons ---------------------------------------------------------
    def click_update(self):
        update = f"{self._scope()}//button[contains(@class,'update-button') and not(@disabled)]"
        if self._section and self._is_visible(update, timeout=5000):
            self._click(update, "'Update' button")
            self.page.locator(f"xpath={self._scope()}//button[contains(@class,'update-button')]").first.wait_for(
                state="hidden", timeout=15000)
            self.page.wait_for_timeout(1500)
            return
        self._click_button("Update")

    def click_save(self):
        self._click_button("Save")

    def click_submit(self):
        self._click_button("Submit")

    # ----- location preference --------------------------------------------
    def search_and_select_city(self, city):
        first_selector = self._dropdown_selector(1)
        if not self._is_visible(first_selector, timeout=5000):
            first_selector = self.locators.SEARCH_CITY_DROPDOWN
        self._click(first_selector, "Search city dropdown")
        self.page.keyboard.type(city, delay=60)
        option = self._wait_any(
            [
                f"//span[@class='select-option-with-icon'][{_ci(city, exact=False)}]",
                f"{DROPDOWN_OPTION}[{_ci(city, exact=False)}]",
                self.locators.FIRST_CITY_OPTION,
            ],
            timeout=10000,
        )
        if not option:
            raise AssertionError(f"No search result for city '{city}'")
        self._click(option, f"City option {city}")
        self._selected_city = city

    def validate_location_in_section(self, section):
        assert self._selected_city, "No location was selected earlier"
        self._assert_section_has(section, self._selected_city)

    def update_location(self, section, city):
        self.edit_section(section)
        self.search_and_select_city(city)
        for name in ("Update", "Submit"):
            if self._is_visible(self._button_xpath(name), timeout=2000):
                self._click_button(name)
                break

    # ----- work type preferences ------------------------------------------
    # The work type select opens a modal with checkbox cards, not an ant dropdown.
    def _open_work_type_dropdown(self):
        if not self._is_visible(WORKTYPE_CARD, timeout=500):
            self._click("//div[@data-testid='job-preference.sector-select']", "Work type dropdown")

    def validate_work_type_options(self):
        self._open_work_type_dropdown()
        assert self._is_visible(WORKTYPE_CARD, timeout=10000), "No presuggested work type options visible"

    def _select_work_type_card(self, number):
        """Scroll the modal list until card `number` exists, then tick its checkbox."""
        cards = self.page.locator(f"xpath={WORKTYPE_CARD}")
        scroller = self.page.locator("xpath=//div[contains(@class,'checkbox-option-list-items')]").first
        for _ in range(15):
            if cards.count() >= number:
                break
            scroller.evaluate("el => { el.scrollTop = el.scrollHeight; }")
            self.page.wait_for_timeout(500)
        card = cards.nth(number - 1)
        assert card.count(), f"Work type option {number} not found in the list"
        card.scroll_into_view_if_needed()
        checkbox = card.locator("[role='checkbox']").first
        for _ in range(3):
            if checkbox.get_attribute("aria-checked") == "true":
                return
            card.click()
            self.page.wait_for_timeout(500)
        assert checkbox.get_attribute("aria-checked") == "true", f"Work type option {number} could not be selected"

    def select_work_types(self, numbers):
        self._open_work_type_dropdown()
        for number in numbers:
            self._select_work_type_card(number)
        self._click(WORKTYPE_MODAL_SAVE, "Work type modal Save button")

    # ----- education -------------------------------------------------------
    def validate_options_visible(self, label):
        assert self._is_visible(f"//*[{_ci(label, exact=False)}]", timeout=15000), \
            f"'{label}' options not visible"

    def select_option_button(self, option):
        self._click_button(option)

    def validate_course_type_field(self):
        assert self._is_visible(f"//*[{_ci('course type', exact=False)}]", timeout=10000), \
            "Select course type field not visible"

    def select_third_course_type(self):
        self._click(self.locators.THIRD_COURSE_TYPE_OPTION, "Third course type")

    def select_first_specialization(self):
        self._click(self.locators.FIRST_SPECIALIZATION_OPTION, "First specialization")

    # ----- work experience -------------------------------------------------
    def _latest_entry(self):
        """The newest 'Experience N' block; every Add Experience appends a new one."""
        xpath = f"({self._scope()}//div[@class='wx-step-entry'])[last()]"
        try:
            self.page.locator(f"xpath={xpath}").scroll_into_view_if_needed(timeout=3000)
            # Bring the entry's top into view so its fields and dropdown popups are visible.
            self.page.locator(f"xpath={xpath}").evaluate("e => e.scrollIntoView({block: 'start'})")
        except Exception:
            pass
        return xpath

    def select_experience_type(self, experience_type):
        self._click(f"{self._latest_entry()}//button[@role='radio'][{_ci(experience_type)}]",
                    f"Experience type '{experience_type}'")

    def select_date(self, kind, month_pos, year_pos):
        """kind is 'start' or 'end'; positions are 1-based or 'last'."""
        entry = self._latest_entry()
        for part, pos in (("month", month_pos), ("year", year_pos)):
            self._click(f"{entry}//div[contains(@data-testid,'{kind}-{part}-select')]/div[contains(@class,'ant-select-selector')]",
                        f"{kind} date {part} dropdown")
            # The popup is position:fixed and can sit below the viewport, so click the option via JS.
            self.page.wait_for_timeout(300)
            options = self.page.locator(f"xpath={DROPDOWN_OPTION}")
            options.first.wait_for(state="attached", timeout=5000)
            idx = options.count() - 1 if pos == "last" else int(pos) - 1
            options.nth(idx).evaluate("e => e.click()")
            self.page.wait_for_timeout(300)

    def tick_currently_working(self):
        self._click(f"{self._latest_entry()}//span[@role='checkbox']", "Currently working checkbox")

    def add_company_and_title(self, company, title):
        entry = self._latest_entry()
        self._fill(f"{entry}//input[@placeholder='Company name']", company, "Company name")
        self._fill(f"{entry}//input[@placeholder='Job title']", title, "Job title")
        self._added_companies.append(company)

    def click_add_experience(self):
        self._click_button("Add experience", exact=False)

    def validate_work_experience_added(self, section):
        assert self._added_companies, "No work experience was added"
        company = self._added_companies[-1]
        # While the form is open the saved values sit in inputs, not in the section text.
        in_input = f"{self._section_xpath(section)}//input[@value=\"{company}\"]"
        if self._is_visible(in_input, timeout=3000):
            return
        self._assert_section_has(section, company)

    # ----- language proficiency -------------------------------------------
    def add_language(self, language_dropdown_index, language=None, language_position=None, levels=()):
        self._click(self._dropdown_selector(language_dropdown_index), "Select language dropdown")
        self._pick_option(position=language_position, text=language)
        self._click(self._dropdown_selector(language_dropdown_index + 1), "Select proficiency dropdown")
        for level in levels:
            self._pick_option(text=level)
        self.press_escape()

    def click_add_language(self):
        self._click_button("Add language", exact=False)

    # ----- resume ----------------------------------------------------------
    def click_button_by_name(self, name):
        if "browse" in name.lower():
            self._chooser = None
            self.page.once("filechooser", lambda chooser: setattr(self, "_chooser", chooser))
        self._click_button(name)

    def upload_resume(self):
        assert RESUME_FILE.exists(), f"Resume file missing: {RESUME_FILE}"
        end = time.time() + 10
        while self._chooser is None and time.time() < end:
            self.page.wait_for_timeout(200)
        if self._chooser is not None:
            self._chooser.set_files(str(RESUME_FILE))
        else:
            self.page.locator("input[type='file']").first.set_input_files(str(RESUME_FILE))
        self._chooser = None

    def go_up_and_click_tab(self, tab):
        self.page.evaluate("window.scrollTo(0, 0)")
        self.click_tab(tab)

    def validate_popup_and_click(self, popup, button):
        assert self._is_visible(f"//*[{_ci(popup, exact=False)}]", timeout=10000), f"'{popup}' popup not visible"
        self._click_button(button)

    def validate_resume_uploaded(self, section):
        self._assert_section_has(section, RESUME_FILE.stem)

    # ----- terms and conditions -------------------------------------------
    def accept_terms(self):
        self._click(self.locators.TERMS_AND_CONDITIONS_CHECKBOX, "Terms and conditions checkbox")

    def validate_button_enabled(self, name):
        button = self._first_visible(self._button_xpath(name, scoped=False))
        button.wait_for(state="visible", timeout=10000)
        assert button.is_enabled(), f"'{name}' button is disabled"

    def click_named_button(self, name):
        self._click(self._button_xpath(name, scoped=False), f"'{name}' button")

    def validate_consent_message(self, message, status):
        assert self._is_visible(f"//*[{_ci(message, exact=False)}]", timeout=15000), \
            f"Consent message not shown: {message}"
        assert self._wait_any(
            [self.locators.JOBS_CONNECT_PROFILE_SETUP_COMPLETION_STATUS_BAR,
             f"//*[{_ci(status, exact=False)}]"],
            timeout=10000,
        ), f"'{status}' completion status bar not visible"

    def validate_can_proceed(self):
        assert self._is_visible(self.locators.JOBS_CONNECT_PROFILE_SETUP_COMPLETION_STATUS_BAR, timeout=10000), \
            "Job connect profile setup status bar not visible"

    # ----- job application -------------------------------------------------
    def click_view_job_openings(self):
        self._click(self.locators.VIEW_JOB_OPENINGS_BUTTON, "View Job Openings button", timeout=20000)

    def click_first_job_card(self):
        """Open the first job; returns the new tab when the job opens in one, else None."""
        assert self._is_visible(self.locators.FIRST_JOB_CARD, timeout=20000), "No job openings listed"
        card = self._first_visible(self.locators.FIRST_JOB_CARD)
        try:
            with self.page.context.expect_page(timeout=8000) as new_page_info:
                card.click()
            new_page = new_page_info.value
            new_page.wait_for_load_state("domcontentloaded", timeout=30000)
            self.page = new_page
            return new_page
        except Exception:
            self.page.wait_for_load_state("domcontentloaded", timeout=30000)
            return None

    def click_apply(self):
        self._click(self.locators.APPLY_BUTTON, "Apply button", timeout=15000)

    def click_submit_application(self):
        self._click(self.locators.SUBMIT_APPLICATION_BUTTON, "Submit Application button", timeout=15000)

    def click_home_menu(self):
        self._click(self.locators.HOME_MENU, "Home menu")
