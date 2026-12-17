import importlib.util
import sys
import time
from pathlib import Path

from pages.base_page import BasePage
from utils.logger import log


_LOCATOR_MODULE_NAME = "_student_ai_plan_builder_locators"
_LOCATOR_MODULE_PATH = (
    Path(__file__).resolve().parents[2]
    / "locators"
    / "new_user_locators"
    / "student_AI_PlanBuilder.locators.py"
)
_LOCATOR_SPEC = importlib.util.spec_from_file_location(
    _LOCATOR_MODULE_NAME, _LOCATOR_MODULE_PATH
)
if _LOCATOR_SPEC is None or _LOCATOR_SPEC.loader is None:
    raise ImportError(f"Unable to load locators from {_LOCATOR_MODULE_PATH}")
_LOCATOR_MODULE = importlib.util.module_from_spec(_LOCATOR_SPEC)
sys.modules.setdefault(_LOCATOR_MODULE_NAME, _LOCATOR_MODULE)
_LOCATOR_SPEC.loader.exec_module(_LOCATOR_MODULE)
StudentAIPlanBuilderLocators = _LOCATOR_MODULE.StudentAIPlanBuilderLocators

OPTION_TIMEOUT = 60000
RESPONSE_TIMEOUT = 90000
_OPTION_SELECTOR = (
    "button:visible, [role='button']:visible, [role='option']:visible"
)
_FALLBACK_OPTION_SELECTOR = "[role='listitem']:visible, li:visible"
_QUICK_CHAT_OPTION = (
    "//*[self::button or @role='button' or self::a]"
    "[contains(normalize-space(.), 'Quick Chat')]"
)
_QUICK_CHAT_MIC_ICON = (
    "svg[class*='mic' i], [aria-label*='mic' i], [data-testid*='mic' i]"
)
_RESUMED_PROMPT_MARKER = (
    "I am currently working, and I have completed my studies."
)
_NON_OPTION_LABELS = {
    "back", "close", "delete", "delete plan", "resume", "send",
}


class StudentAIPlanBuilderPage(BasePage):
    """Actions and validations for the student AI Plan Builder flow."""

    PLAN_BUILDER_BACK_ARROW = (
        StudentAIPlanBuilderLocators.GENIE_AI_PLAN_BUILDER_BACK_NAVIGATION_ARROW
    )
    GENIE_BACK_ARROW = StudentAIPlanBuilderLocators.GENIE_AI_BACK_ARROW
    # EXPLORE_CAREERS_OPTIONS_CTA was renamed to EXPLORING_CTA; WELCOME_SECTION
    # was removed from the locator file, so a derived fallback is kept here.
    EXPLORING_CTA = getattr(
        StudentAIPlanBuilderLocators, "EXPLORING_CTA",
        getattr(StudentAIPlanBuilderLocators, "EXPLORE_CAREERS_OPTIONS_CTA",
                "//button[@data-testid='home.goal-plan.card.entry.starter.career_path']"),
    )
    WELCOME_SECTION = getattr(
        StudentAIPlanBuilderLocators, "WELCOME_SECTION",
        "(//span[normalize-space()='Wadhwani Skilling.AI'])",
    )
    HOME_LOCATORS = (
        StudentAIPlanBuilderLocators.USER_NAME_ON_WELCOME_SECTION,
        StudentAIPlanBuilderLocators.AI_PLAN_BUILDER_CARD,
        StudentAIPlanBuilderLocators.GENIE_AI_PLAN_BUILDER_BOTTOM_CARD,
    )

    def verify_visible(self, description):
        key = " ".join(description.strip().lower().replace('"', "").split())
        if "genie ai plan builder" in key and "bottom card" in key:
            self.validate_genie_bottom_card()
            return
        if "ai plan builder" in key and "card" in key:
            self.validate_visible(
                StudentAIPlanBuilderLocators.AI_PLAN_BUILDER_CARD,
                "AI Plan Builder card",
            )
            return
        if "quick chat" in key and "arrow" in key:
            self.validate_quick_chat_arrow()
            return
        if "quick chat" in key and "option" in key:
            self.validate_quick_chat_option()
            return
        if "previous chat" in key or "chat history" in key:
            self.validate_quick_chat_history()
            return
        if "selected previous chat" in key:
            self.validate_selected_quick_chat()
            return
        if "response from the ai" in key:
            self.validate_response_received()
            return
        if "genie ai plan builder" in key and "conversation page" in key:
            self.validate_genie_conversation_page()
            return
        if "previous conversation resumed" in key:
            self.validate_resumed_conversation()
            return
        if "start applying for jobs" in key:
            self.validate_start_applying_section()
            return
        if "jobs connect" in key:
            self.validate_jobs_connect_section()
            return
        raise ValueError(
            f"No AI Plan Builder target mapped for 'the user should be able to see "
            f"the {description}'"
        )

    def validate_welcome_section(self):
        self.validate_visible(
            self.WELCOME_SECTION,
            "Welcome to Wadhwani Skilling.AI section",
        )

    def validate_user_name(self):
        self.validate_visible(
            StudentAIPlanBuilderLocators.USER_NAME_ON_WELCOME_SECTION,
            "User name in the welcome section",
        )

    def validate_jobs_connect_section(self):
        """The locked Jobs Connect section shown to a new student on home."""
        section = self.first_visible(
            (
                getattr(StudentAIPlanBuilderLocators, "JOBS_CONNECT_SECTION",
                        "//section[@data-testid='screen.new-student-dashboard.jobs-locked']"),
                "(//section[contains(@data-testid,'jobs-locked')])[1]",
            ),
            timeout=OPTION_TIMEOUT // 3,
        )
        assert section is not None, "Jobs Connect section is not visible on the home page"
        self.scroll_into_view(section)
        self.show_element(section)
        text = " ".join(section.inner_text().split())
        assert "jobs connect" in text.lower(), \
            f"Jobs Connect section does not show its heading (text: {text[:120]!r})"
        # The section's data-testid marks it as locked ("jobs-locked"); log any
        # disabled control inside it as extra detail rather than requiring one.
        disabled = section.locator(
            "button:disabled, input:disabled, select:disabled, [aria-disabled='true'], "
            "[class*='disabled' i], [class*='lock' i]"
        ).count()
        log.info("Validated the locked Jobs Connect section (%d disabled/locked elements)",
                 disabled)

    def validate_start_applying_section(self, section_name="Start applying for jobs"):
        section = self.first_visible(
            (
                f"(//*[self::h1 or self::h2 or self::h3 or self::h4 or self::p "
                f"or self::span or self::div][normalize-space()='{section_name}'])[1]",
            ),
            timeout=OPTION_TIMEOUT // 4,
        )
        if section is None:
            section = self.page.get_by_text(section_name, exact=False).first
            section.wait_for(state="visible", timeout=OPTION_TIMEOUT)
        self.show_element(section)

        has_disabled_control = section.evaluate(
            """el => {
                const selector = "button:disabled, input:disabled, select:disabled, "
                    + "[aria-disabled='true'], .ant-select-disabled";
                let parent = el;
                while (parent && parent !== document.body) {
                    if (parent.querySelector(selector)) return true;
                    parent = parent.parentElement;
                }
                return false;
            }"""
        )
        assert has_disabled_control, \
            f"'{section_name}' section has no disabled dropdown/control"
        log.info("Validated the %s section and disabled control", section_name)

    CTA_LABELS = ("Exploring", "Building skills", "Getting ready", "Applying")

    @staticmethod
    def _cta_locators(label):
        """Button-text locators for a home CTA (derived, not in the locator file)."""
        locators = [
            f"(//button[normalize-space()='{label}'])[1]",
            f"(//button[.//*[normalize-space()='{label}']])[1]",
            f"(//button[contains(normalize-space(.), '{label}')])[1]",
        ]
        if label.lower() in {"exploring", "explore careers options"}:
            locators.insert(0, StudentAIPlanBuilderPage.EXPLORING_CTA)
        return locators

    def validate_ctas_and_arrow_icons(self, labels=None):
        for label in labels or self.CTA_LABELS:
            button = self.first_visible(self._cta_locators(label), timeout=OPTION_TIMEOUT // 4)
            assert button is not None, f"{label} CTA is not visible on the home page"
            self.show_element(button)
            has_arrow = button.locator(
                "svg, img, [aria-label*='arrow' i], [class*='arrow' i]"
            ).count() > 0
            assert has_arrow, f"{label} CTA does not contain an arrow icon"
            log.info("Validated %s CTA and arrow icon", label)

    # --- Genie AI Plan Builder onboarding popup -------------------------
    # GENIE_AI_PLAN_BUILDER_POPUP uses a React-generated id (':rr:') that can
    # change between builds, so dialog-based fallbacks follow it.
    _POPUP_LOCATORS = (
        StudentAIPlanBuilderLocators.GENIE_AI_PLAN_BUILDER_POPUP,
        "(//*[@data-testid='screen.goal-chat.intro'])[1]",
        "(//*[@role='dialog'][.//button[normalize-space()='Next' or normalize-space()='Start']])[1]",
    )

    def _popup_visible(self, timeout=3000):
        return self.first_visible(self._POPUP_LOCATORS, timeout=timeout) is not None

    def click_explore_careers_options(self, label="Exploring"):
        self.click_required(
            self._cta_locators(label), f"{label} CTA", timeout=OPTION_TIMEOUT // 4
        )
        # The CTA now opens the Genie onboarding popup for a new plan; a resumed
        # plan goes straight to the conversation screen.
        self.page.wait_for_function(
            """sels => sels.some(sel => {
                const r = document.evaluate(sel, document, null,
                    XPathResult.FIRST_ORDERED_NODE_TYPE, null).singleNodeValue;
                return r && r.getClientRects().length > 0;
            })""",
            arg=[StudentAIPlanBuilderLocators.AI_INPUT_FIELD, *self._POPUP_LOCATORS[:2]],
            timeout=OPTION_TIMEOUT,
        )
        log.info("Validated navigation after clicking the %s CTA", label)

    def ensure_conversation_page(self, label="Exploring"):
        if self.is_visible(StudentAIPlanBuilderLocators.AI_INPUT_FIELD, timeout=3000):
            return
        if self._popup_visible():
            return
        self.click_explore_careers_options(label)

    def click_cta(self, label="Exploring"):
        """Click a home CTA; skip when its popup/conversation is already open."""
        if self.first_visible(self._cta_locators(label), timeout=5000) is None and (
            self._popup_visible(timeout=2000)
            or self.is_visible(StudentAIPlanBuilderLocators.AI_INPUT_FIELD, timeout=2000)
        ):
            log.info("%s flow is already open - skipping the CTA click", label)
            return
        self.click_explore_careers_options(label)

    def validate_cta_navigation(self, label="Exploring"):
        """Click the CTA and confirm the Genie intro popup (or the chat) opens.

        The flow is left open: the next scenario continues on the intro popup.
        """
        self.click_explore_careers_options(label)

    def validate_genie_popup(self, label="Exploring"):
        popup = self.first_visible(self._POPUP_LOCATORS, timeout=10000)
        if popup is None:
            # The popup is not open (e.g. the scenario starts on the home page):
            # open it from the CTA, or from Resume when the plan already started.
            if self.first_visible(self._cta_locators(label), timeout=3000) is not None:
                log.info("Genie popup not open - clicking the %s CTA", label)
                self.click_explore_careers_options(label)
            elif self.is_visible(StudentAIPlanBuilderLocators.AI_PLAN_RESUME_BUTTON, timeout=3000):
                log.info("Genie popup not open - clicking Resume on the plan in progress")
                self.click(StudentAIPlanBuilderLocators.AI_PLAN_RESUME_BUTTON,
                           "AI Plan Builder Resume button", timeout=OPTION_TIMEOUT // 4)
            popup = self.first_visible(self._POPUP_LOCATORS, timeout=OPTION_TIMEOUT // 3)
        assert popup is not None, "Genie AI Plan Builder popup is not visible"
        self.show_element(popup)
        log.info("Validated the Genie AI Plan Builder popup")

    def _click_popup_button(self, name, locator, screen):
        self.click_required(
            (
                locator,
                f"(//*[@role='dialog']//button[normalize-space()='{name}'])[1]",
                f"(//button[contains(normalize-space(.), '{name}')])[1]",
            ),
            f"{name} button on the {screen} popup screen",
            timeout=OPTION_TIMEOUT // 4,
        )
        self.pause(800)

    def click_popup_next(self, screen="first"):
        self._click_popup_button("Next", StudentAIPlanBuilderLocators.NEXT_BUTTON, screen)

    def click_popup_start(self):
        self._click_popup_button("Start", StudentAIPlanBuilderLocators.START_BUTTON, "third")

    def validate_conversation_screen(self):
        self.validate_visible(
            StudentAIPlanBuilderLocators.AI_INPUT_FIELD,
            "AI Plan Builder conversation input field",
            timeout=OPTION_TIMEOUT,
        )

    def send_message_and_wait(self, prompt):
        self.enter_prompt_and_send(prompt)
        self.wait_for_response()

    def validate_quick_chat_arrow(self):
        self.validate_visible(
            StudentAIPlanBuilderLocators.QUICK_CHAT_ARROW,
            "Quick Chat history arrow",
        )

    def click_quick_chat_arrow(self):
        self.click(
            StudentAIPlanBuilderLocators.QUICK_CHAT_ARROW,
            "Quick Chat history arrow",
            timeout=OPTION_TIMEOUT,
        )
        self.wait_for_visible(
            StudentAIPlanBuilderLocators.FIRST_PREVIOUS_CHAT,
            timeout=OPTION_TIMEOUT,
        )

    def validate_quick_chat_option(self):
        self.validate_visible(_QUICK_CHAT_OPTION, "Quick Chat option")

    def click_quick_chat_option(self):
        self.click(_QUICK_CHAT_OPTION, "Quick Chat option", timeout=OPTION_TIMEOUT)
        self.wait_for_visible(
            StudentAIPlanBuilderLocators.QUICK_CHAT_ARROW,
            timeout=OPTION_TIMEOUT,
        )

    def validate_quick_chat_history(self):
        history_list = StudentAIPlanBuilderLocators.FIRST_PREVIOUS_CHAT
        if not self.is_visible(history_list, timeout=2000):
            self.click(
                StudentAIPlanBuilderLocators.QUICK_CHAT_ARROW,
                "Quick Chat history button",
                timeout=OPTION_TIMEOUT,
            )
        self.wait_for_visible(history_list, timeout=OPTION_TIMEOUT)
        assert self.page.locator(history_list).count() > 0, \
            "The Quick Chat history sidebar contains no previous chats"
        log.info("Validated the Quick Chat history sidebar")

    def select_first_quick_chat(self):
        self.validate_quick_chat_history()
        first_chat = self.wait_for_visible(
            StudentAIPlanBuilderLocators.FIRST_PREVIOUS_CHAT,
            timeout=OPTION_TIMEOUT,
        )
        self._selected_quick_chat_text = (first_chat.inner_text() or "").strip()
        assert self._selected_quick_chat_text, \
            "The first previous Quick Chat has no visible label"
        self.click(
            StudentAIPlanBuilderLocators.FIRST_PREVIOUS_CHAT,
            "First previous Quick Chat",
            timeout=OPTION_TIMEOUT,
        )
        self.wait_for_visible(self._chat_input_locator(), timeout=OPTION_TIMEOUT)

    # Text that only appears once a previous plan conversation has loaded
    # (the chat first shows grey skeleton placeholders while it fetches).
    _LOADED_CHAT_MARKERS = (
        _RESUMED_PROMPT_MARKER, "Learning about you", "AI Time", "Total Time",
    )

    def validate_selected_quick_chat(self):
        self.wait_for_visible(self._chat_input_locator(), timeout=OPTION_TIMEOUT)
        selected_chat = getattr(self, "_selected_quick_chat_text", "")
        assert selected_chat, "No previous Quick Chat has been selected"
        # The sidebar label ("Exploring") is not repeated inside the chat
        # window, so wait for the conversation itself to finish loading.
        markers = [selected_chat, *self._LOADED_CHAT_MARKERS]
        prompt = getattr(self, "_pending_prompt", None)
        if prompt:
            markers.append(prompt[:60])
        try:
            self.page.wait_for_function(
                """markers => {
                    const text = document.body ? document.body.innerText : "";
                    return markers.some(m => m && text.includes(m));
                }""",
                arg=markers,
                timeout=RESPONSE_TIMEOUT,
            )
        except Exception as error:
            raise AssertionError(
                "The selected previous Quick Chat conversation did not load in the "
                f"chat window (looked for: {markers})"
            ) from error
        log.info("Validated the selected previous Quick Chat conversation")

    def _chat_input_locator(self):
        candidates = (
            StudentAIPlanBuilderLocators.AI_INPUT_FIELD,
            StudentAIPlanBuilderLocators.GENIE_AI_PLAN_BUILDER_INPUT_FIELD,
        )
        for locator in candidates:
            if self.is_visible(locator, timeout=2000):
                return locator
        raise AssertionError("No visible AI Plan Builder or Quick Chat input field")

    def send_quick_chat_message_and_wait(self, message):
        self.enter_prompt_and_send(
            message,
            input_locator=self._chat_input_locator(),
        )
        self.wait_for_response()

    def validate_response_received(self):
        assert getattr(self, "_response_received", False), \
            "No AI response has been confirmed for the submitted message"
        log.info("Validated the AI response")

    _HOME_NAV_LINK = (
        "(//header//*[self::a or self::button][normalize-space()='Home'])[1]",
        "(//*[self::a or self::button][normalize-space()='Home'])[1]",
    )

    def _return_home_if_in_chat(self):
        """A previous scenario can end inside the Genie chat; go back to home."""
        if not (self.is_visible(StudentAIPlanBuilderLocators.AI_INPUT_FIELD, timeout=2000)
                or self.is_visible(self.PLAN_BUILDER_BACK_ARROW, timeout=1000)):
            return
        log.info("Still on the Genie chat screen - returning to the home page")
        if self.is_visible(self.PLAN_BUILDER_BACK_ARROW, timeout=1000):
            self.click(self.PLAN_BUILDER_BACK_ARROW, "Plan Builder back arrow",
                       timeout=OPTION_TIMEOUT // 4)
        if self.is_visible(StudentAIPlanBuilderLocators.AI_INPUT_FIELD, timeout=2000):
            self.click_first_visible(self._HOME_NAV_LINK, "Home link",
                                     timeout=OPTION_TIMEOUT // 6)
        self.first_visible(self.HOME_LOCATORS, timeout=OPTION_TIMEOUT // 3)

    def validate_genie_bottom_card(self):
        card = StudentAIPlanBuilderLocators.GENIE_AI_PLAN_BUILDER_BOTTOM_CARD
        if not self.is_visible(card, timeout=5000):
            self._return_home_if_in_chat()
            if not self.is_visible(card, timeout=5000):
                self.scroll_to_bottom()
        element = self.validate_visible(
            card, "Genie AI Plan Builder bottom card", timeout=OPTION_TIMEOUT // 3,
        )
        self.scroll_into_view(element)

    def focus_genie_bottom_card_and_validate_controls(self):
        self.validate_genie_bottom_card()
        input_field = self.wait_for_visible(
            StudentAIPlanBuilderLocators.GENIE_AI_PLAN_BUILDER_INPUT_FIELD,
            timeout=OPTION_TIMEOUT,
        )
        self.show_element(input_field)
        input_field = self.click(
            StudentAIPlanBuilderLocators.GENIE_AI_PLAN_BUILDER_INPUT_FIELD,
            "Genie AI Plan Builder input field",
            timeout=OPTION_TIMEOUT,
        )
        assert input_field.evaluate(
            "element => document.activeElement === element"
        ), "The Genie AI Plan Builder input field did not receive focus"

        card = self.element(
            StudentAIPlanBuilderLocators.GENIE_AI_PLAN_BUILDER_BOTTOM_CARD
        )
        mic_icon = card.locator(_QUICK_CHAT_MIC_ICON).first
        mic_icon.wait_for(state="visible", timeout=OPTION_TIMEOUT)
        log.info("Validated the Genie AI Plan Builder input focus and mic icon")

    def enter_genie_message_and_send(self, message):
        self.enter_prompt_and_send(
            message,
            input_locator=StudentAIPlanBuilderLocators.GENIE_AI_PLAN_BUILDER_INPUT_FIELD,
            send_locator=StudentAIPlanBuilderLocators.GENIE_AI_PLAN_BUILDER_SEND_ARROW,
        )

    def validate_genie_conversation_page(self):
        self.wait_for_visible(
            StudentAIPlanBuilderLocators.AI_INPUT_FIELD,
            timeout=OPTION_TIMEOUT,
        )
        log.info("Validated the Genie AI Plan Builder conversation page")

    def _visible_options(self):
        elements = self.page.locator(_OPTION_SELECTOR)
        options = []
        for index in range(elements.count()):
            element = elements.nth(index)
            if not element.is_enabled():
                continue
            label = (element.inner_text() or "").strip()
            if not label:
                label = (
                    element.get_attribute("aria-label")
                    or element.get_attribute("title")
                    or ""
                ).strip()
            if label.lower() not in _NON_OPTION_LABELS:
                options.append(element)

        if options:
            return options

        elements = self.page.locator(_FALLBACK_OPTION_SELECTOR)
        return [
            elements.nth(index)
            for index in range(elements.count())
            if (elements.nth(index).inner_text() or "").strip()
        ]

    def _wait_for_options(self, minimum=1):
        self.wait_for_visible(
            StudentAIPlanBuilderLocators.AI_INPUT_FIELD,
            timeout=OPTION_TIMEOUT,
        )
        deadline = time.monotonic() + OPTION_TIMEOUT / 1000
        options = []
        while time.monotonic() < deadline:
            options = self._visible_options()
            if len(options) >= minimum:
                return options
            self.page.wait_for_timeout(250)
        assert len(options) >= minimum, \
            f"Expected at least {minimum} visible Plan Builder options, found {len(options)}"
        return options

    def validate_career_options(self):
        options = self._wait_for_options()
        assert options, "No career options are visible"
        log.info("Validated the career options list")

    def validate_four_qualification_options_and_select_first(self):
        options = self._wait_for_options(minimum=4)
        assert len(options) == 4, \
            f"Expected 4 qualification options, found {len(options)}"
        self._click_option(options[0], "first qualification option")
        self._wait_for_options(minimum=4)

    def validate_four_field_options(self):
        options = self._wait_for_options(minimum=4)
        assert len(options) == 4, f"Expected 4 field options, found {len(options)}"
        log.info("Validated the four field options")

    def click_third_option(self):
        options = self._wait_for_options(minimum=3)
        self._click_option(options[2], "third field option")
        self._wait_for_options()

    def _click_option(self, option, description):
        self.show_element(option)
        option.click(timeout=OPTION_TIMEOUT)
        log.info("Clicked %s", description)

    def validate_work_interests(self):
        options = self._wait_for_options()
        assert options, "No work-interest options are visible"
        log.info("Validated the work-interest options")

    def enter_prompt_and_send(self, prompt, input_locator=None, send_locator=None):
        input_locator = input_locator or StudentAIPlanBuilderLocators.AI_INPUT_FIELD
        send_locator = send_locator or StudentAIPlanBuilderLocators.AI_INPUT_FIELD_SEND_ARROW
        self.enter_text(
            input_locator,
            prompt,
            "AI Plan Builder input field",
            timeout=OPTION_TIMEOUT,
        )
        self.click(
            send_locator,
            "AI Plan Builder send arrow",
            timeout=OPTION_TIMEOUT,
        )
        self._pending_prompt = prompt
        self._response_received = False

    def wait_for_response(self):
        prompt = getattr(self, "_pending_prompt", None)
        assert prompt, "Cannot wait for an AI response before sending a prompt"
        self.page.wait_for_function(
            """prompt => {
                const text = document.body ? document.body.innerText : "";
                const promptIndex = text.lastIndexOf(prompt);
                return promptIndex >= 0
                    && text.slice(promptIndex + prompt.length).trim().length >= 20;
            }""",
            arg=prompt,
            timeout=RESPONSE_TIMEOUT,
        )
        self._response_received = True
        log.info("Validated an AI response after the submitted prompt")

    def validate_resumed_conversation(self):
        self.wait_for_visible(
            StudentAIPlanBuilderLocators.AI_INPUT_FIELD,
            timeout=OPTION_TIMEOUT,
        )
        prompt = getattr(self, "_pending_prompt", None)
        prompt = prompt or _RESUMED_PROMPT_MARKER
        self.page.get_by_text(prompt, exact=False).first.wait_for(
            state="visible", timeout=OPTION_TIMEOUT
        )
        log.info("Validated the resumed AI Plan Builder conversation")

    def click_back_and_validate_home(self, back_locator=None):
        self.click(
            back_locator or self.PLAN_BUILDER_BACK_ARROW,
            "Plan Builder back arrow",
            timeout=OPTION_TIMEOUT,
        )
        self.validate_any_visible(
            self.HOME_LOCATORS,
            "Wadhwani Skilling.AI home section",
            timeout=OPTION_TIMEOUT // 3,
        )

    def resume_conversation(self):
        self.validate_visible(
            StudentAIPlanBuilderLocators.AI_PLAN_RESUME_BUTTON,
            "AI Plan Builder Resume button",
            timeout=OPTION_TIMEOUT,
        )
        self.click(
            StudentAIPlanBuilderLocators.AI_PLAN_RESUME_BUTTON,
            "AI Plan Builder Resume button",
            timeout=OPTION_TIMEOUT,
        )
        self.wait_for_visible(
            StudentAIPlanBuilderLocators.AI_INPUT_FIELD,
            timeout=OPTION_TIMEOUT,
        )

    def click_delete_menu(self):
        self.click(
            StudentAIPlanBuilderLocators.AI_PLAN_DELETE_MENU,
            "AI Plan Builder delete menu",
            timeout=OPTION_TIMEOUT,
        )

    def click_delete_plan_menu_item(self):
        self.click(
            StudentAIPlanBuilderLocators.AI_PLAN_BUILDER_DELETE_BUTTON,
            "AI Plan Builder delete menu item",
            timeout=OPTION_TIMEOUT,
        )

    def confirm_delete_plan(self):
        self.click(
            StudentAIPlanBuilderLocators.DELETE_PLAN_CONFIRM_BUTTON,
            "Delete Plan confirmation button",
            timeout=OPTION_TIMEOUT,
        )

    _PROGRESS_CARD = "(//*[starts-with(@data-testid,'home.goal-plan.card.progress')])[1]"

    def validate_fresh_plan_options(self):
        """After deleting a plan, home shows the fresh 4-option entry card again."""
        for locator in (self._PROGRESS_CARD, StudentAIPlanBuilderLocators.AI_PLAN_RESUME_BUTTON):
            self.page.locator(locator).first.wait_for(state="hidden", timeout=OPTION_TIMEOUT)
        self.validate_any_visible(
            (
                getattr(StudentAIPlanBuilderLocators, "AI_PLAN_BUILDER_4_OPTIONS_SCREEN",
                        "//section[@data-testid='home.goal-plan.card.entry']"),
                StudentAIPlanBuilderLocators.AI_PLAN_BUILDER_CARD,
            ),
            "AI Plan Builder 4 options screen",
            timeout=OPTION_TIMEOUT // 2,
        )
        self.validate_ctas_and_arrow_icons()
        log.info("Validated the AI Plan Builder 4 option screen is shown freshly again")

    def validate_plan_card_deleted(self):
        self.page.locator(
            StudentAIPlanBuilderLocators.AI_PLAN_BUILDER_CARD
        ).wait_for(state="hidden", timeout=OPTION_TIMEOUT)
        log.info("Validated the AI Plan Builder card was deleted")
