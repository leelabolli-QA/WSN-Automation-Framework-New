"""Page object for the "Collaborate with Assessments" course journey.

Drives features/newuser.feature > the @Collaborate_Lti scenarios: register ->
join the batch with its key -> Programs & Courses -> In progress -> the
Collaborate course -> the vocational popup -> course overview -> the
certificate name popup -> the Collaborate activity (Pair activity, Group Role
Play, Group Case Study: sections, speaker audio, "Reflect on the activity",
chip cards, answers, score and feedback) -> back to the course content page.

WHY IT SUBCLASSES TryActivityPage
---------------------------------
The course page, the Overview modal, the one-time "Check your name for your
certificate" modal and the LTI iframe are the same markup as the Try course,
so those checks and the cross-frame lookups (_locate / _find / _require) are
INHERITED. Only the Collaborate course and activity are defined here.

HOW THE FLOW IS SELECTED
------------------------
The scenarios start from the shared registration steps and have no Given of
their own, so ownership comes from the scenario's @Collaborate_Lti tag - see
owns(). Every Collaborate-only wording lives in collaborate_lti_steps.py and
calls this page object directly.

WHERE THE LOCATORS COME FROM
----------------------------
collaborate_lti_locators.py, read as it is: the home/course locators are on
CollaborateLtiLocators, the activity ones are module-level names below the
class. _locator() reads a name from either place, so the file keeps working
if those lines are later moved into the class.
"""

import re

from locators.new_user_locators import collaborate_lti_locators as _collab_module
from locators.new_user_locators.Try_Activity_locators import TryActivityLocators as TL
from locators.new_user_locators.business_planner_locators import (
    BusinessPlannerLocators as BP,
)
from locators.new_user_locators.think_activity_locators import (
    ThinkActivityLocators as TA,
)
from locators.xpath import UPPER
from pages.Newuser.business_planner_page import BusinessPlannerPage
from pages.Newuser.try_activity_page import TryActivityPage, _norm, _xpath_literal
from utils.helpers import attach_screenshot

CL = _collab_module.CollaborateLtiLocators


def _locator(*names):
    """A collaborate_lti_locators.py value, from the class or from the module.

    Several names are tried in order, for a locator that has been renamed.
    """
    for name in names:
        value = getattr(CL, name, None) or getattr(_collab_module, name, None)
        if value is not None:
            return value
    raise AttributeError(f"collaborate_lti_locators.py has no '{names[0]}' locator")


class _CollaborateLocators:
    """The Collaborate locators, resolved once (see _locator)."""
    COURSE_HEADING = _locator("DEV_COLLABORATE_ACTIVITY_HEADING")
    VOCATIONAL_POPUP = _locator("VOCATIONAL_POPUP")
    TRADE_VOCATIONAL_FIELD = _locator("TRADE_VOCATIONAL_FIELD")
    VOCATIONAL_INPUT_FIELD = _locator("VOCATIONAL_INPUT_FIELD")
    FIRST_OPTION = _locator("FIRST_OPTION")
    EXPECTED_PROGRAM_COMPLETION_SECTION = _locator("EXPECTED_PROGRAM_COMPLETION_SECTION")
    MONTHS_DROPDOWN = _locator("MONTHS_DROPDOWN")
    FIRST_MONTH_OPTION = _locator("FIRST_MONTH_OPTION")
    YEAR_DROPDOWN = _locator("YEAR_DOWN", "YEAR_DROPDOWN")
    FIRST_YEAR_OPTION = _locator("FIRST_YEAR_OPTION")
    SUBMIT_BUTTON = _locator("SUBMIT_BUTTON")
    MODULE_HEADING = _locator("COLLABORATE_MODULE_HEADING")
    LESSON_DROPDOWN = _locator("COLLABORATE_LESSON_DROPDOWN")
    START_BUTTON = _locator("COLLABORATE_START_BUTTON")
    RESULT_BUTTON = _locator("COLLABORATE_RESUME_BUTTON")
    PAIR_ACTIVITY_CARD = _locator("PAIR_ACTIVITY_CARD")
    GROUP_ROLE_PLAY_CARD = _locator("GROUP_ROLE_PLAY_CARD")
    GROUP_CASE_STUDY_CARD = _locator("GROUP_CASE_STUDY_CARD")
    PARTICIPANTS_SECTION = _locator("PARTICIPANTS_SECTION")
    BACKGROUND_INFORMATION_SECTION = _locator("BACKGROUND_INFORMATION_SECTION")
    BACKGROUND_INFORMATION_SPEAKER_ICON = _locator("BACKGROUND_INFORMATION_SPEAKER_ICON")
    ACTIVITY_INSTRUCTIONS = _locator("ACTIVITY_INSTRUCTIONS")
    ACTIVITY_INSTRUCTION_SPEAKER_ICON = _locator("ACTIVITY_INSTRUCTION_SPEAKER_ICON")
    I_ICON = _locator("I_ICON")
    CERTIFICATE_PROGRESS_SECTION = _locator("CERTIFICATE_PROGRESS_SECTION")
    SECOND_START_BUTTON = _locator("COLLABORATE_SECOND_START_BUTTON")
    VIEW_ACTIVITY_ARROW = _locator("VIEW_ACTIVITY_ARROW")
    REFLECT_ON_THE_ACTIVITY_BUTTON = _locator("REFLECT_ON_THE_ACTIVITY_BUTTON")
    LESSON_THIRD_CHIP_CARD = _locator("LESSON_THIRD_CHIP_CARD")
    INPUT_FIELD = _locator("INPUT_FIELD")
    SEND_ICON = _locator("SEND_ICON")
    FEEDBACK_SECTION = _locator("FEEDBACK_SECTION")
    ACTIVITIES_BACK_ARROW = _locator("COLLABORATE_ACTIVITIES_BACK_ARROW_ICON")
    ROLEPLAY_FIRST_CHIP_CARD = _locator("ROLEPLAY_FIRST_CHIPCARD")
    CONCEPT_FIRST_CHIP_CARD = _locator("CONCEPT_FIRST_CHIP_CARD")
    STUDENT_THIRD_CHIP_CARD = _locator("STUDENT_THIRD_CHIP_CARD")
    COLLABORATE_BACK_ARROW = _locator("COLLABORATE_BACK_ARROW")
    CASE_STUDY_SECTION = _locator("CASE_STUDY_SECTION")
    QUESTIONS_FOR_DISCUSSION_SECTION = _locator("QUESTIONAS_OF_DISCUSSION_SECTION",
                                                "QUESTIONS_FOR_DISCUSSION_SECTION")
    SPEAKER_ICON = _locator("SPEAKER_ICON")


L = _CollaborateLocators


def _heading(text):
    """An <h1>-<h6> or <p> heading whose text equals `text`, case-insensitively."""
    return (f"//*[self::h1 or self::h2 or self::h3 or self::h4 or self::h5 or self::h6 or self::p]"
            f"[{UPPER}={_xpath_literal(_norm(text).upper())}]")


class _CollaborateDerived:
    """XPaths derived here for checks collaborate_lti_locators.py has no entry for.

    Kept in the page object rather than the locator file. The ones marked
    "best guess" were not captured from the live course.
    """
    # Programs & Courses: the "In progress" section heading (best guess).
    IN_PROGRESS_SECTION = ("//*[self::h1 or self::h2 or self::h3 or self::h4 or self::h5 or self::h6"
                           " or self::p or self::span or self::div[not(*)]]"
                           f"[contains({UPPER}, 'IN PROGRESS')]")
    # The open options of an Ant Design select (vocational, months, year).
    VISIBLE_SELECT_OPTION = "//div[contains(@class,'ant-select-item-option-content')]"
    # COLLABORATE_MODULE_HEADING is a generated React id (base-ui-:rdl:) that
    # can change between builds, so the module title text is the fallback.
    MODULE_HEADING = (L.MODULE_HEADING
                      + "|//*[self::button or self::p][contains(" + UPPER + ", 'COLLABORATE')]"
                      "[ancestor::section[@id='course-details-toc']]")
    COURSE_OVERVIEW_SECTION = (CL.COURSE_CONTENT_HEADING + "|" + CL.COURSE_CURRICULUM_SECTION
                               + "|" + L.CERTIFICATE_PROGRESS_SECTION)
    OVERVIEW_POPUP = CL.COURSE_OVERVIEW_MODAL + "|" + CL.ABOUT_COURSE_PANEL
    CHIP_CARDS = "//p[contains(@class,'student-text')]"
    ACTIVITY_CARDS = {
        "pair activity": L.PAIR_ACTIVITY_CARD,
        "group role play": L.GROUP_ROLE_PLAY_CARD,
        "role play": L.GROUP_ROLE_PLAY_CARD,
        "group case study": L.GROUP_CASE_STUDY_CARD,
        "case study": L.GROUP_CASE_STUDY_CARD,
    }
    COLLABORATE_BACK_ARROW = L.COLLABORATE_BACK_ARROW + "|" + TA.LESSON_BACK_ARROW
    # The reflection answer is sent with a Submit button; the send icon is
    # the fallback for the older chat-style input.
    SEND_ANSWER = L.SUBMIT_BUTTON + "|" + L.SEND_ICON


D = _CollaborateDerived

# Scenario tags (lower-cased, without "@") that select this flow.
COLLABORATE_SCENARIO_TAGS = {"collaborate_lti"}
# How long the AI-backed steps (reflection chips, scoring) may take.
AI_RESPONSE_TIMEOUT_MS = 120000
# How long an in-activity element gets to appear.
ACTIVITY_TIMEOUT_MS = 30000
# Pause after a speaker icon so its audio can play.
SPEAKER_LISTEN_MS = 5000
# Answers the group case study may ask for before its feedback screen.
MAX_CASE_STUDY_ANSWERS = 8

# Sections inside an activity, by lower-cased name. Anything else is looked
# up by its heading text.
_SECTIONS = {
    "participants": L.PARTICIPANTS_SECTION,
    "background information": L.BACKGROUND_INFORMATION_SECTION,
    "activity instruction": L.ACTIVITY_INSTRUCTIONS,
    "activity instructions": L.ACTIVITY_INSTRUCTIONS,
    "case study": L.CASE_STUDY_SECTION,
    "questions for discussion": L.QUESTIONS_FOR_DISCUSSION_SECTION,
}
# Speaker icons, by lower-cased section name. The locator file's speaker
# XPaths match every speaker on the screen, so each section's own speaker is
# found from its heading first (see play_section_speaker) and these are the
# fallback.
_SPEAKERS = {
    "background information": L.BACKGROUND_INFORMATION_SPEAKER_ICON,
    "activity instruction": L.ACTIVITY_INSTRUCTION_SPEAKER_ICON,
    "activity instructions": L.ACTIVITY_INSTRUCTION_SPEAKER_ICON,
}
# What shows that an activity's content opened.
_ACTIVITY_CONTENT_MARKERS = {
    "pair activity": L.PARTICIPANTS_SECTION,
    "group role play": L.PARTICIPANTS_SECTION,
    "group case study": L.CASE_STUDY_SECTION,
}


def _activity_key(name):
    """'pair activity', 'Group Role play card', 'Role play card' -> a card key."""
    key = _norm(re.sub(r"\bcard\b", "", name, flags=re.I))
    if key in ("role play", "group role play"):
        return "group role play"
    if key in ("case study", "group case study"):
        return "group case study"
    if key in ("pair", "pair activity"):
        return "pair activity"
    raise ValueError(f"'{name}' is not one of the Collaborate activities: "
                     "Pair Activity, Group Role Play, Group Case Study")


class CollaborateLtiPage(TryActivityPage):

    # Its own flow flag and shared instance.
    _shared_instance = None
    _active = False
    # The feature the shared instance belongs to (see _sync_feature).
    _feature_ref = None

    COURSE_NAME = "Collaborate with Assessments"

    _COURSE_LOCATORS = {
        "Collaborate with Assessments": L.COURSE_HEADING,
    }

    # ---------- shared "the user should be able to see the ..." wordings ----------
    _VIEW_TARGETS = dict(TryActivityPage._VIEW_TARGETS)
    _VIEW_TARGETS.update({
        '"programs & courses" option': (CL.COURSES_AND_PROGRAMS_HEADING, "page", False),
        '"my career advisor" option': (CL.MY_CAREER_ADVISOR_HEADING, "page", False),
        '"personal pitch trainer" option': (CL.PERSONAL_PITCH_TRAINER_HEADING, "page", False),
        '"interview coach" option': (CL.INTERVIEW_COACH_HEADING, "page", False),
        '"forums" option': (CL.FORUMS_HEADING, "page", False),
    })

    _NAVIGATION_CHECKS = dict(TryActivityPage._NAVIGATION_CHECKS)
    _NAVIGATION_CHECKS.update({
        "home": [CL.EXPLORE_THINGS_TO_DO_HEADING, BP.HOME_BUTTON],
        "course content": [CL.COURSE_CURRICULUM_SECTION, CL.COURSE_CONTENT_HEADING, CL.COURSE_OVERVIEW_INFO_TRIGGER],
        "course overview": [CL.COURSE_CURRICULUM_SECTION, CL.COURSE_CONTENT_HEADING],
    })
    _COURSE_PAGE_DESTINATIONS = {"course content", "course overview"}

    # ------------------------------------------------------------------
    # flow selection
    # ------------------------------------------------------------------

    @classmethod
    def owns(cls, context):
        """True when the running scenario is tagged @Collaborate_Lti."""
        scenario = getattr(context, "scenario", None)
        tags = getattr(scenario, "effective_tags", None) or getattr(scenario, "tags", None) or []
        if not any(str(tag).lower() in COLLABORATE_SCENARIO_TAGS for tag in tags):
            cls._active = False
            return False
        cls._sync_feature(context)
        if not cls._active:
            cls.activate()
        return True

    @classmethod
    def _sync_feature(cls, context):
        """Drop the shared instance when a new feature run starts.

        environment.py's before_feature does not reset this class, so a second
        feature in the same run would otherwise inherit this one's state.
        """
        feature = getattr(context, "feature", None)
        if feature is not cls._feature_ref:
            cls._feature_ref = feature
            cls._shared_instance = None

    def __init__(self, page):
        super().__init__(page)
        self._vocational_selected = False
        self._completion_selected = set()
        self._open_activity = None

    # ==================================================================
    # small helpers
    # ==================================================================

    def _show(self, locator, description, timeout=ACTIVITY_TIMEOUT_MS):
        """Require `locator` in any frame, scroll to it, highlight it."""
        element = self._require(locator, description, timeout=timeout)
        self.scroll_into_view(element)
        self.highlight(element)
        print(f"Validated: {description}")
        return element

    def _click_first_visible_option(self, preferred, description):
        """Click `preferred` when it is showing, else the first visible select option.

        Ant Design keeps a closed dropdown's options in the DOM, so a plain
        positional option XPath can point at a hidden one.
        """
        element = self._find(preferred, timeout=3000)
        if element is None:
            options = self.page.locator(D.VISIBLE_SELECT_OPTION).filter(visible=True)
            options.first.wait_for(state="visible", timeout=15000)
            element = options.first
        self.highlight(element)
        element.click(timeout=10000, force=True)
        print(f"Selected {description}")
        self.page.wait_for_timeout(1000)

    def _mirror_certificate_state(self):
        """Share whether the certificate modal is up with the page objects the
        shared certificate steps use (Try's and BusinessPlanner's)."""
        for owner in (TryActivityPage, BusinessPlannerPage):
            try:
                owner.for_page(self.page)._certificate_popup_shown = self._certificate_popup_shown
            except Exception:
                pass

    # ==================================================================
    # home / Programs & Courses / course page
    # ==================================================================

    def verify_on_home_screen(self):
        self._wait_for_page_ready()
        if self.first_visible([CL.EXPLORE_THINGS_TO_DO_HEADING, CL.COURSES_AND_PROGRAMS_HEADING,
                               BP.HOME_BUTTON], timeout=30000) is None:
            raise AssertionError("The home screen did not load")
        print("On the home screen")
        attach_screenshot(self.page, "Home screen")

    def open_programs_and_courses_and_close_popup(self, label):
        """Open Programs & Courses and close the personalised preference popup if it opens."""
        self.open_programs_and_courses(label)
        if self.is_visible(TL.PERSONALISED_PREFERENCE_CLOSE_ICON, timeout=8000):
            self.close_personalised_preference_popup()
            print("Closed the personalised preference popup")
        else:
            print("No personalised preference popup to close")
        attach_screenshot(self.page, f"'{label}' screen")

    def open_course_from_section(self, section, course):
        """Scroll to the Programs & Courses section and open the course card."""
        self._wait_for_page_ready()
        heading = self.first_visible([D.IN_PROGRESS_SECTION], timeout=10000) \
            if _norm(section) == "in progress" else self.first_visible([_heading(section)], timeout=10000)
        if heading is None:
            self.scroll_to_bottom()
            heading = self._find(D.IN_PROGRESS_SECTION if _norm(section) == "in progress"
                                 else _heading(section), timeout=10000)
        if heading is not None:
            self.scroll_into_view(heading)
            self.highlight(heading)
            print(f"Scrolled to the '{section}' section")
        else:
            print(f"'{section}' section heading not found with its best-guess locator - "
                  "looking for the course card directly")

        locator = self._COURSE_LOCATORS.get(course) or _heading(course)
        cards = self.page.locator(locator).filter(visible=True)
        attempts = 0
        while cards.count() == 0 and attempts < 8:
            if not self._click_if_present(CL.CAROUSEL_RIGHT_ARROW_BUTTON,
                                          f"carousel next arrow ({attempts + 1})", timeout=4000):
                break
            self.page.wait_for_timeout(1200)
            attempts += 1
        card = cards.first
        card.wait_for(state="visible", timeout=20000)
        self.scroll_into_view(card)
        self.highlight(card)
        card.click(force=True)
        print(f"Clicked the '{course}' course card")
        self.page.wait_for_timeout(4000)
        self._course_content_url = self.page.url
        attach_screenshot(self.page, f"'{course}' course opened")

    def navigate_to_course_content(self):
        """Be on the course content page.

        Once the vocational course has been chosen (previous scenario), a
        popup that is still open is completed here - expected completion month
        and year, then Submit - because nothing else in the flow closes it.
        """
        if self._vocational_selected and self.is_visible(L.VOCATIONAL_POPUP, timeout=3000):
            self.complete_vocational_popup()
        if not self.is_visible(CL.COURSE_CURRICULUM_SECTION, timeout=8000):
            self._return_to_course_content()
            if self._vocational_selected and self.is_visible(L.VOCATIONAL_POPUP, timeout=5000):
                self.complete_vocational_popup()
        self._wait_for_page_ready()
        if self.first_visible([CL.COURSE_CURRICULUM_SECTION, CL.COURSE_CONTENT_HEADING,
                               L.VOCATIONAL_POPUP], timeout=30000) is None:
            raise AssertionError("The course content page did not load")
        print("On the course content page")
        attach_screenshot(self.page, "Course content page")

    # ---------- the vocational popup ----------

    def verify_popup(self, name):
        key = _norm(name)
        if key == "vocational":
            self._show(L.VOCATIONAL_POPUP, "the vocational popup")
        elif key == "overview":
            self._show(D.OVERVIEW_POPUP, "the overview popup", timeout=15000)
        else:
            raise ValueError(f"No locator mapped for the '{name}' popup")
        attach_screenshot(self.page, f"'{name}' popup")

    def verify_vocational_dropdown(self):
        self._show(L.TRADE_VOCATIONAL_FIELD, "the Trade/Vocational course dropdown")
        self._show(L.VOCATIONAL_INPUT_FIELD, "the vocational input field")
        attach_screenshot(self.page, "Trade/Vocational course dropdown")

    def search_vocational_course(self, text):
        field = self._require(L.VOCATIONAL_INPUT_FIELD, "The vocational input field")
        self.highlight(field)
        field.click()
        field.fill("")
        # Typed key by key: the list is searched as the user types.
        field.press_sequentially(text, delay=120)
        options = self.page.locator(D.VISIBLE_SELECT_OPTION).filter(visible=True)
        options.first.wait_for(state="visible", timeout=30000)
        print(f"Entered '{text}' - {options.count()} suggestions listed")
        attach_screenshot(self.page, "Vocational suggestions")

    def select_first_vocational_option(self):
        self._click_first_visible_option(L.FIRST_OPTION, "the first suggested vocational course")
        self._vocational_selected = True
        attach_screenshot(self.page, "Vocational course selected")

    _COMPLETION_DROPDOWNS = {
        "month": (L.MONTHS_DROPDOWN, L.FIRST_MONTH_OPTION),
        "year": (L.YEAR_DROPDOWN, L.FIRST_YEAR_OPTION),
    }

    def select_first_completion_option(self, which):
        """Open the expected-completion month/year dropdown and pick its first option."""
        dropdown, option = self._COMPLETION_DROPDOWNS[which]
        self._show(L.EXPECTED_PROGRAM_COMPLETION_SECTION, "the expected program completion section")
        self._activity_click(dropdown, f"the {which} dropdown")
        self.page.wait_for_timeout(1000)
        self._click_first_visible_option(option, f"the first {which}")
        self._close_open_select()
        self._completion_selected.add(which)
        attach_screenshot(self.page, f"First {which} selected")

    def _close_open_select(self):
        """Close a select list that stays open after a pick (multi-selects).

        Tab, not Escape: Escape also closes the vocational popup itself.
        """
        options = self.page.locator(D.VISIBLE_SELECT_OPTION).filter(visible=True)
        if options.count():
            self.page.keyboard.press("Tab")
            self.page.wait_for_timeout(500)

    def complete_vocational_popup(self):
        """Fill whatever the steps left (month/year), then Submit."""
        print("Completing the vocational popup (Submit)")
        if self._find(L.EXPECTED_PROGRAM_COMPLETION_SECTION, timeout=5000) is not None:
            for which in ("month", "year"):
                if which not in self._completion_selected:
                    self.select_first_completion_option(which)
        self._activity_click(L.SUBMIT_BUTTON, "the vocational popup's Submit button")
        self.page.wait_for_timeout(3000)
        if self.is_visible(L.VOCATIONAL_POPUP, timeout=3000):
            raise AssertionError("The vocational popup is still open after Submit")
        attach_screenshot(self.page, "Vocational popup submitted")

    # ---------- course overview ----------

    def open_info_icon(self):
        self._wait_for_page_ready()
        icon = self._find(f"{L.I_ICON}|{CL.COURSE_OVERVIEW_INFO_TRIGGER}", timeout=20000)
        if icon is None:
            raise AssertionError("There is no 'i' icon next to the course name")
        self.highlight(icon)
        icon.click(force=True)
        print("Clicked the 'i' icon")
        self.page.wait_for_timeout(2000)

    def verify_overview_details(self):
        required = {
            "course image": CL.COURSE_OVERVIEW_IMAGE_SECTION,
            "course duration": CL.COURSE_DURATION,
            "course language": BP.COURSE_LANGUAGE,
            "course lessons": BP.NUMBER_OF_LESSONS,
            "course assessments": BP.NUMBER_OF_ASSESSMENTS,
        }
        missing = [label for label, locator in required.items()
                   if not self.is_visible(locator, timeout=10000)]
        if self.first_visible([BP.COURSE_DESCRIPTION, BP.COURSE_DESCRIPTION_FALLBACK], timeout=5000) is None:
            missing.append("course description")
        attach_screenshot(self.page, "Overview popup details")
        if missing:
            raise AssertionError(f"The overview popup is missing: {', '.join(missing)}")
        print("Validated the course description, image, duration, language, lessons and assessments")

    def close_overview_popup(self):
        self._click(CL.COURSE_OVERVIEW_MODAL_CLOSE, "the overview popup close icon", timeout=10000)
        self.page.wait_for_timeout(1500)
        if self.is_visible(CL.COURSE_OVERVIEW_MODAL, timeout=2000):
            raise AssertionError("The overview popup is still open after closing it")

    def verify_course_section(self, section):
        if _norm(section) != "course overview":
            raise ValueError(f"No locator mapped for the '{section}' section")
        self._show(D.COURSE_OVERVIEW_SECTION, "the course overview section")
        attach_screenshot(self.page, "Course overview section")

    def _expand_lesson(self):
        """Open the Collaborate lesson unless its Start/Result button shows."""
        action = f"{L.START_BUTTON}|{L.RESULT_BUTTON}"
        if self._find(action, timeout=5000) is not None:
            return
        self._click_if_present(L.LESSON_DROPDOWN, "the Collaborate lesson dropdown", timeout=8000)
        self.page.wait_for_timeout(2000)

    def verify_module(self, name):
        self._show(D.MODULE_HEADING, f"the '{name}' module")
        # "Expand mode": the module's lesson is listed under it.
        self._show(L.LESSON_DROPDOWN, f"the '{name}' module, expanded")
        attach_screenshot(self.page, f"'{name}' module")

    def verify_lesson(self, name):
        self._show(L.LESSON_DROPDOWN, f"the '{name}' lesson")
        attach_screenshot(self.page, f"'{name}' lesson")

    def verify_activity_with_start(self, name):
        self._expand_lesson()
        self._show(L.START_BUTTON, f"the '{name}' activity's Start button")
        attach_screenshot(self.page, f"'{name}' activity with Start")

    # ==================================================================
    # starting the activity / the certificate name popup
    # ==================================================================

    def start_collaborate_activity(self):
        """Click the course page's Start and note the certificate modal.

        Skipped when the modal is already up (the feature clicks Start in two
        consecutive steps) or the activity content is already showing.
        """
        if self.is_visible(BP.CONFIRM_AND_CONTINUE_BUTTON, timeout=2000):
            print("The certificate name popup is already open - Start was clicked before")
            self._certificate_popup_shown = True
            self._mirror_certificate_state()
            return
        if self._find(L.SECOND_START_BUTTON, timeout=3000) is not None:
            print("Already on the Collaborate activity content screen - nothing to start")
            return
        self._expand_lesson()
        self._activity_click(f"{L.START_BUTTON}|{L.RESULT_BUTTON}", "the Collaborate activity's Start button")
        self._activity_frame = None
        self.page.wait_for_timeout(3000)
        self._certificate_popup_shown = (
            self.is_visible(BP.VALIDATE_REVIEW_PROFILE_SECTION, timeout=8000)
            or self.is_visible(BP.CONFIRM_AND_CONTINUE_BUTTON, timeout=2000))
        self._mirror_certificate_state()
        if self._certificate_popup_shown:
            print("Certificate name confirmation popup displayed")
            attach_screenshot(self.page, "Certificate name confirmation popup")
        else:
            self._capture_activity_frame(poll_steps=8)
            attach_screenshot(self.page, "Collaborate activity opened")

    def confirm_certificate_and_start_again(self):
        if self._certificate_popup_shown or self.is_visible(BP.CONFIRM_AND_CONTINUE_BUTTON, timeout=3000):
            self.tick_certificate_acknowledgement()
            self._click(BP.CONFIRM_AND_CONTINUE_BUTTON, "the 'Confirm & Continue' button", timeout=10000)
            self.page.wait_for_timeout(3000)
            if self.is_visible(BP.VALIDATE_REVIEW_PROFILE_SECTION, timeout=3000):
                raise AssertionError("The certificate name popup is still open after Confirm & Continue")
        else:
            print("Certificate popup was not shown - nothing to confirm")
        self._certificate_popup_shown = False
        self._mirror_certificate_state()
        attach_screenshot(self.page, "Back on the course content screen")
        self.start_collaborate_activity()

    # ==================================================================
    # the Collaborate activity
    # ==================================================================

    def verify_activity_start_screen(self):
        self._show(L.SECOND_START_BUTTON, "the Collaborate activity's START button")
        attach_screenshot(self.page, "Collaborate activity content screen")

    def click_second_start(self):
        self._activity_click(L.SECOND_START_BUTTON, "the Collaborate activity's START button")
        self.page.wait_for_timeout(4000)
        attach_screenshot(self.page, "Clicked START")

    def verify_activities_screen(self):
        for name in ("pair activity", "group role play", "group case study"):
            self._show(D.ACTIVITY_CARDS[name], f"the '{name}' card")
        self._open_activity = None
        attach_screenshot(self.page, "Collaborate activities screen")

    # The activities screen is a table laid out in columns: the header row
    # names the activities (Pair Activity | Group Role Play | Group Case
    # Study) and the row below holds each one's "View Activity" cell, under
    # its header. A finished activity's cell shows its score instead, so the
    # n-th "View Activity" on the screen is not the n-th activity.
    _COLUMN_INDEX_JS = "e => { const c = e.closest('td,th'); return c ? c.cellIndex : -1; }"

    def _view_activity_cell(self, key):
        """The cell under the activity's column header, and its frame."""
        card = D.ACTIVITY_CARDS[key]
        frame = self._locate(card, timeout=15000)
        if frame is None:
            raise AssertionError(f"The '{key}' card is not on the activities screen")
        header = frame.locator(card).first
        column = header.evaluate(self._COLUMN_INDEX_JS)
        if column >= 0:
            cell = frame.locator(f"//tr[td[contains(@class,'activity-play-action')]]/*[{column + 1}]").first
            return frame, cell
        # Not a table cell: the action cell horizontally below the header.
        print(f"The '{key}' header is not a table cell - matching its cell by position")
        box = header.bounding_box()
        cells = frame.locator("//td[contains(@class,'activity-play-action')]")
        best, best_distance = None, None
        for index in range(cells.count()):
            other = cells.nth(index).bounding_box()
            if not box or not other:
                continue
            distance = abs((other["x"] + other["width"] / 2) - (box["x"] + box["width"] / 2))
            if best_distance is None or distance < best_distance:
                best, best_distance = cells.nth(index), distance
        if best is None:
            raise AssertionError(f"No activity cell under the '{key}' card")
        return frame, best

    def open_activity_card(self, name):
        """Click the "View Activity" under the card's column and wait for its content."""
        key = _activity_key(name)
        card = D.ACTIVITY_CARDS[key]
        if self._find(card, timeout=5000) is None:
            # Inside an activity (possibly a wrong one): back to the list first.
            if self._find(L.ACTIVITIES_BACK_ARROW, timeout=5000) is not None:
                self.back_to_activities()
        _, cell = self._view_activity_cell(key)
        view = cell.locator("xpath=.//p[normalize-space()='View Activity']")
        target = view.first if view.count() else cell
        if not view.count():
            print(f"The '{name}' cell shows no 'View Activity' (finished?) - clicking the cell")
        self.scroll_into_view(target)
        self.highlight(target)
        target.click(force=True)
        print(f"Clicked the '{name}' card's View Activity")
        self._require(_ACTIVITY_CONTENT_MARKERS[key], f"The '{name}' content", timeout=60000)
        self._open_activity = key
        attach_screenshot(self.page, f"'{name}' opened")

    def land_on_activity_content(self, name):
        """Be on the activity's content, opening it from the activities screen if needed."""
        key = _activity_key(name)
        if self._open_activity == key and self._find(_ACTIVITY_CONTENT_MARKERS[key], timeout=10000):
            print(f"On the '{name}' content section")
        else:
            if self._open_activity is not None:
                print(f"'{self._open_activity}' is open, not '{name}' - switching activity")
            self.open_activity_card(key)
        attach_screenshot(self.page, f"'{name}' content section")

    def verify_section(self, section, scroll=False):
        key = _norm(section)
        locator = _SECTIONS.get(key) or _heading(section)
        element = self._require(locator, f"The '{section}' section")
        self.scroll_into_view(element)
        self.highlight(element)
        print(f"Validated the '{section}' section" + (" (scrolled inside the iframe)" if scroll else ""))
        attach_screenshot(self.page, f"'{section}' section")

    def play_section_speaker(self, section):
        key = _norm(section)
        heading = _SECTIONS.get(key) or _heading(section)
        near_heading = (f"({heading})[1]/following::img[starts-with(@id,'azure-speaker')"
                        " or @data-testid='azure-synthesis-speaker.audio-button'][1]")
        speaker = self._find(near_heading, timeout=10000)
        if speaker is None:
            fallback = _SPEAKERS.get(key, L.SPEAKER_ICON)
            print(f"No speaker right after the '{section}' heading - using {fallback}")
            speaker = self._find(fallback, timeout=10000)
        if speaker is None:
            raise AssertionError(f"No speaker icon for the '{section}' section")
        self.scroll_into_view(speaker)
        self.highlight(speaker)
        speaker.click(force=True)
        print(f"Playing the '{section}' audio")
        self.page.wait_for_timeout(SPEAKER_LISTEN_MS)
        attach_screenshot(self.page, f"'{section}' audio")

    def click_reflect(self, label):
        if _norm(label) != "reflect on the activity":
            raise ValueError(f"No locator mapped for the '{label}' card")
        self._activity_click(L.REFLECT_ON_THE_ACTIVITY_BUTTON, "the 'Reflect on the activity' card")
        self._require(D.CHIP_CARDS, "The reflection chip cards", timeout=AI_RESPONSE_TIMEOUT_MS)
        print("The reflection chips loaded")
        attach_screenshot(self.page, "Reflect on the activity")

    def click_chip(self, locator, description, wait_for_input=False):
        self._activity_click(locator, description, timeout=AI_RESPONSE_TIMEOUT_MS)
        self.page.wait_for_timeout(2000)
        if wait_for_input:
            self._require(L.INPUT_FIELD, "The question's input field", timeout=AI_RESPONSE_TIMEOUT_MS)
        attach_screenshot(self.page, f"Clicked {description}")

    def verify_question_input(self):
        self._show(L.INPUT_FIELD, "the question's input field", timeout=AI_RESPONSE_TIMEOUT_MS)
        attach_screenshot(self.page, "Question with input field")

    def send_answer(self, text):
        field = self._require(L.INPUT_FIELD, "The answer input field", timeout=AI_RESPONSE_TIMEOUT_MS)
        self.scroll_into_view(field)
        self.highlight(field)
        field.click()
        field.fill(text)
        print(f"Entered the answer: '{text[:60]}...'")
        self._activity_click(D.SEND_ANSWER, "the answer's submit button")
        self.page.wait_for_timeout(3000)

    def verify_feedback(self):
        self._show(L.FEEDBACK_SECTION, "the score and feedback section", timeout=AI_RESPONSE_TIMEOUT_MS)
        attach_screenshot(self.page, "Score and feedback")

    def answer_until_feedback(self, text, max_answers=MAX_CASE_STUDY_ANSWERS):
        """Send the answer to each question until the feedback screen shows."""
        for number in range(1, max_answers + 1):
            self.send_answer(text)
            ready = self._find(f"{L.FEEDBACK_SECTION}|{L.INPUT_FIELD}", timeout=AI_RESPONSE_TIMEOUT_MS)
            if ready is None:
                raise AssertionError(f"No response after answer {number}")
            if self._find(L.FEEDBACK_SECTION, timeout=3000) is not None:
                print(f"Feedback screen reached after {number} answer(s)")
                return
            print(f"Answer {number} sent - another question is waiting")
        raise AssertionError(f"No feedback screen after {max_answers} answers")

    def back_to_activities(self):
        self._activity_click(L.ACTIVITIES_BACK_ARROW, "the Collaborate Activities back arrow")
        self.page.wait_for_timeout(3000)
        self._open_activity = None

    def verify_on_activities_screen(self):
        self.verify_activities_screen()

    def back_to_course_content(self):
        self._activity_click(D.COLLABORATE_BACK_ARROW, "the Collaborate back arrow")
        self.page.wait_for_timeout(4000)
        self._activity_frame = None
        self._open_activity = None
        self._wait_for_page_ready()
        if not self.is_visible(CL.COURSE_CURRICULUM_SECTION, timeout=15000):
            self._return_to_course_content()
        self.validate_visible(CL.COURSE_CURRICULUM_SECTION, "the course content screen", timeout=20000)
        attach_screenshot(self.page, "Back on the course content screen")
