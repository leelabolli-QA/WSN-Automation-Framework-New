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
        raise ValueError(
            f"No AI Plan Builder target mapped for 'the user should be able to see "
            f"the {description}'"
        )

    def validate_welcome_section(self):
        self.validate_visible(
            StudentAIPlanBuilderLocators.WELCOME_SECTION,
            "Welcome to Wadhwani Skilling.AI section",
        )

    def validate_user_name(self):
        self.validate_visible(
            StudentAIPlanBuilderLocators.USER_NAME_ON_WELCOME_SECTION,
            "User name in the welcome section",
        )

    def validate_start_applying_section(self):
        section = self.page.get_by_text("Start applying for jobs", exact=False).first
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
            "'Start applying for jobs' section has no disabled dropdown/control"
        log.info("Validated the Start applying for jobs section and disabled control")

    def validate_ctas_and_arrow_icons(self):
        targets = (
            (
                StudentAIPlanBuilderLocators.EXPLORE_CAREERS_OPTIONS_CTA,
                "Explore careers options",
            ),
            ("//button[normalize-space()='Build skills for a career']", "Build skills for a career"),
            ("//button[normalize-space()='Get ready to apply for jobs']", "Get ready to apply for jobs"),
            ("//button[normalize-space()='Find a job']", "Find a job"),
        )
        for locator, description in targets:
            button = self.wait_for_visible(locator, timeout=OPTION_TIMEOUT)
            self.show_element(button)
            has_arrow = button.locator(
                "svg, img, [aria-label*='arrow' i], [class*='arrow' i]"
            ).count() > 0
            assert has_arrow, f"{description} CTA does not contain an arrow icon"
            log.info("Validated %s CTA and arrow icon", description)

    def click_explore_careers_options(self):
        self.click(
            StudentAIPlanBuilderLocators.EXPLORE_CAREERS_OPTIONS_CTA,
            "Explore careers options CTA",
            timeout=OPTION_TIMEOUT,
        )
        self.wait_for_visible(
            StudentAIPlanBuilderLocators.AI_INPUT_FIELD,
            timeout=OPTION_TIMEOUT,
        )

    def send_message_and_wait(self, prompt):
        self.enter_prompt_and_send(prompt)
        self.wait_for_response()

    def ensure_conversation_page(self):
        if self.is_visible(StudentAIPlanBuilderLocators.AI_INPUT_FIELD, timeout=3000):
            return
        self.click_explore_careers_options()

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

    def validate_selected_quick_chat(self):
        self.wait_for_visible(self._chat_input_locator(), timeout=OPTION_TIMEOUT)
        selected_chat = getattr(self, "_selected_quick_chat_text", "")
        assert selected_chat, "No previous Quick Chat has been selected"
        assert selected_chat in self.page.locator("body").inner_text(), \
            "The selected previous Quick Chat is not displayed in the chat window"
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

    def validate_genie_bottom_card(self):
        self.validate_visible(
            StudentAIPlanBuilderLocators.GENIE_AI_PLAN_BUILDER_BOTTOM_CARD,
            "Genie AI Plan Builder bottom card",
        )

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
        self.validate_visible(
            StudentAIPlanBuilderLocators.WELCOME_SECTION,
            "Wadhwani Skilling.AI home section",
            timeout=OPTION_TIMEOUT,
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

    def validate_plan_card_deleted(self):
        self.page.locator(
            StudentAIPlanBuilderLocators.AI_PLAN_BUILDER_CARD
        ).wait_for(state="hidden", timeout=OPTION_TIMEOUT)
        log.info("Validated the AI Plan Builder card was deleted")
