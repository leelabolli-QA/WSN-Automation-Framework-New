"""Page object for the "Dev-Try activity-Self serve" course journey.

Drives features/newuser.feature > the @TRY_Activity scenarios: register -> Home ->
Programs & Courses -> Dev-Try activity-Self serve -> enroll -> the three Try
activities (job role + prompt, AI audio, AI image) -> every activity ticked as
completed on the course page.

WHY IT SUBCLASSES BusinessPlannerPage
-------------------------------------
Up to the first activity the Try course is the same kind of course as
BusinessPlanner-LTI: a self-serve catalogue course opened from the Programs &
Courses carousel, enrolled through the first/second "Enroll Now" popup, whose
first activity start raises the one-time "Review Your Certificate Name" modal.
That markup is shared, so the carousel paging, the Overview modal, the
enrollment popup checks, the certificate modal and Confirm & Continue are
INHERITED (the same way DoLtiPage reuses ThinkActivityPage). Only what differs
is defined here: the course and activity names, and the three Try activities.

HOW THE FLOW IS SELECTED
------------------------
newuser.feature's course scenarios share several step wordings and behave's
step registry is global, so one definition serves every course and routes to
the page object that owns the running scenario. The Try scenarios start from
the shared registration steps and have no Given of their own to activate the
flow with, so ownership comes from the scenario's @TRY_Activity tag - see owns().

WHERE THE TRY CONTENT LIVES
---------------------------
The activities render inside an LTI iframe whose URL is not pinned down, so
in-activity elements are looked up in the captured activity frame first, then
in every other frame, then the page itself (_locate()). That also covers an
activity rendered inline.

The AI-backed steps (prompt feedback, audio generation, prompt evaluation)
wait up to AI_RESPONSE_TIMEOUT_MS for the response.
"""

import re
import time

from locators.new_user_locators.Try_Activity_locators import TryActivityLocators as TL
from locators.new_user_locators.business_planner_locators import (
    BusinessPlannerLocators as BP,
)
from locators.new_user_locators.think_activity_locators import (
    ThinkActivityLocators as TA,
)
from locators.xpath import UPPER
from pages.Newuser.business_planner_page import BusinessPlannerPage
# Programs & Courses card / screen locators live with the B2C flow, which
# loads them from its "&"-named locator file.
from pages.Newuser.student_B2C_try_selfserve_page import (
    StudentB2CAndTrySelfServeLocators as B2C,
)
from utils.helpers import attach_screenshot

class _TryDerived:
    """XPaths derived from Try_Activity_locators.py for checks it has no entry for.

    Kept here rather than in the locator file: they are built from the
    locator file's own values (the course card) or are generic list/option
    selectors. The activity-card, tick and back-arrow selectors come from
    think_activity_locators.py, whose course page markup this course shares.
    The two marked "best guess" were not captured from the live Try course.
    """
    DEV_TRY_ACTIVITY_CARD = (TL.DEV_TRY_ACTIVITY_HEADING
                             + "/ancestor::div[contains(@class,'learning-item-card')][1]")
    DEV_TRY_ACTIVITY_CARD_IMAGE = DEV_TRY_ACTIVITY_CARD + "//img"
    DEV_TRY_ACTIVITY_CARD_DURATION = DEV_TRY_ACTIVITY_CARD + "//p[contains(@class,'meta-text')]"
    DEV_TRY_ACTIVITY_CARD_ARROW = DEV_TRY_ACTIVITY_CARD + "//button[contains(@class,'arrow-btn')]"
    # On the detail page the card's <h4> title is the page <h1>.
    COURSE_TITLE_HEADING = "//h1[normalize-space()='Dev-Try activity-Self serve']"
    RADIO_OPTIONS = "//input[@type='radio']"
    AUDIO_VOICE_OPTIONS = "//input[contains(@value,'voice')]"
    # SPEAKER_ICON without its [1], so every option's speaker is matched.
    ALL_SPEAKER_ICONS = "//div[@class='try-speaker-button-container']"
    # The "->" of the "<-  ->" button pair under the activity panel (see the
    # feedback-screen screenshot). Not captured from the DOM yet, so several
    # shapes are tried in order; the one that matched is logged, and when none
    # does the arrow buttons' HTML is logged so the exact XPath can be copied.
    NEXT_ACTIVITY_ARROW_CANDIDATES = (
        "//button[contains(translate(@aria-label,'NEXT','next'),'next')]",
        "//button[.//img[contains(@class,'ArrowRight') or contains(@class,'arrow-right')"
        " or contains(translate(@alt,'NEXTRIGH','nextrigh'),'next')"
        " or contains(translate(@alt,'NEXTRIGH','nextrigh'),'right')]]",
        "//img[contains(@class,'ArrowRight') or contains(@class,'arrow-right')]",
        "//button[contains(@class,'next') or contains(@class,'right-arrow') or contains(@class,'arrow-right')]",
        # Structural: the second of two adjacent icon-only buttons (<- then ->).
        "//button[not(normalize-space())][.//img or .//*[name()='svg']]"
        "[preceding-sibling::*[1][self::button][not(normalize-space())]]",
    )
    # Best guess: a soft check only.
    COMPLETION_TICK_ICON = ("//div[contains(@class,'ant-modal')]//img"
                            "|//img[contains(@alt,'tick') or contains(@alt,'success') or contains(@class,'tick')]")


D = _TryDerived

# Scenario tags (lower-cased, without "@") that select this flow.
TRY_SCENARIO_TAGS = {"try_activity", "try_lti"}
# How long the AI-backed steps may take to answer.
AI_RESPONSE_TIMEOUT_MS = 120000
# How long an in-activity element gets to appear.
ACTIVITY_TIMEOUT_MS = 30000
# Polling interval for the cross-frame lookups.
FIND_POLL_MS = 500

ACTIVITY_NAMES = {
    1: "DEV :: Try Activity 1",
    2: "DEV :: Try Activity 2",
    3: "DEV :: Try Activity 3",
}

# 'the user clicks on the "<label>" button' arrives with these shapes too:
#   DEV :: Try Activity 1" activity "Start
#   Let me enter my job role" option and clicks on the "next
_ACTIVITY_ACTION_LABEL = re.compile(r'^(?P<activity>.+?)" activity "(?P<action>start|resume)$', re.I)
_OPTION_THEN_BUTTON_LABEL = re.compile(r'^(?P<option>.+?)" option and clicks on the "(?P<button>.+)$', re.I)


def _norm(text):
    """Collapse whitespace and lower-case - the lookup key format."""
    return " ".join((text or "").split()).lower()


def _xpath_literal(text):
    """Quote `text` for use inside an XPath expression."""
    return f'"{text}"' if "'" in text else f"'{text}'"


class TryActivityPage(BusinessPlannerPage):

    # Its own flow flag and shared instance - inheriting them would make
    # TryActivityPage.is_active() answer for the BusinessPlanner flow as well.
    _shared_instance = None
    _active = False

    COURSE_NAME = "Dev Try Activity - Self Serve"

    # ---------- "the user clicks on the ..." targets ----------

    _COURSE_LOCATORS = {
        "Dev Try Activity - Self Serve": TL.DEV_TRY_ACTIVITY_HEADING,
        "Dev-Try activity-Self serve": TL.DEV_TRY_ACTIVITY_HEADING,
    }

    # Course-page activity title, positional Start and Resume (the fallbacks
    # for the name-based ACTIVITY_ACTION_BUTTON_BY_NAME).
    _ACTIVITY_LOCATORS = {
        1: (TL.DEV_TRY_ACTIVITY_1, TL.DEV_TRY_ACTIVITY_1_START_BUTTON, TL.DEV_TRY_ACTIVITY_1_RESUME_BUTTON),
        2: (TL.DEV_TRY_ACTIVITY_2, TL.DEV_TRY_ACTIVITY_2_START_BUTTON, TL.DEV_TRY_ACTIVITY_2_RESUME_BUTTON),
        3: (TL.DEV_TRY_ACTIVITY_3, TL.DEV_TRY_ACTIVITY_3_START_BUTTON, TL.DEV_TRY_ACTIVITY_3_RESUME_BUTTON),
    }

    # Buttons inside an activity, by lower-cased label. Anything else falls
    # back to a case-insensitive text match (_activity_button_locator).
    _ACTIVITY_BUTTONS = {
        "next": TL.NEXT_BUTTON,
        "submit": TL.SUBMIT_BUTTON,
        "continue": TL.CONTINUE_BUTTON,
        "try again": TL.TRY_AGAIN_BUTTON,
        "generate audio": TL.GENERATE_AUDIO_BUTTON,
        "finish": TL.FINISH_BUTTON,
        "evaluate my prompt": TL.EVALUATE_MY_PROMPT_BUTTON,
    }

    _JOB_ROLE_OPTIONS = {
        "pick a random job role for me": TL.PICK_A_RENDOM_JOB_ROLE_FOR_ME_BUTTON,
        "let me enter my job role": TL.LET_ME_ENTER_MY_JOB_ROLE_BUTTON,
    }

    # Labels still handled by BusinessPlannerPage.click_button (page buttons
    # and the certificate modal) rather than inside the activity.
    _INHERITED_BUTTONS = {"Home", "Not now", "Confirm & Continue"}

    _BACK_ARROW = f"{TL.TRY_ACTIVITY_BACK_ARROW_BUTTON}|{TA.LESSON_BACK_ARROW}"

    # ---------- "the user should be able to see the ..." targets ----------
    #
    # Starts from the inherited map (home cards, enrollment popup, certificate
    # modal and "lesson completion status" are shared markup) and adds the
    # Try-course entries. Same (locator, scope, soft) format as the parent.
    _VIEW_TARGETS = dict(BusinessPlannerPage._VIEW_TARGETS)
    _VIEW_TARGETS.update({
        # Courses listing
        '"courses offered by wadhwani foundation" section': (
            TL.COURSES_OFFERED_BY_WADHWANI_FOUNDATION_HEADING, "page", False),
        '"dev try activity - self serve" course': (TL.DEV_TRY_ACTIVITY_HEADING, "page", False),
        'dev try activity - self serve course image': (
            [D.DEV_TRY_ACTIVITY_CARD_IMAGE, BP.COURSE_CARD + "//img"], "page", True),
        'dev try activity - self serve course duration': (
            [D.DEV_TRY_ACTIVITY_CARD_DURATION, TL.COURSE_DURATION], "page", False),
        'course navigation button': (
            [D.DEV_TRY_ACTIVITY_CARD_ARROW, TL.CAROUSEL_RIGHT_ARROW_BUTTON], "page", False),

        # Course detail
        '"dev try activity - self serve" course title': (D.COURSE_TITLE_HEADING, "page", False),
        '"enroll now" button': (TL.ENROLL_NOW_BUTTON, "page", False),

        # Certificate profile name popup (first activity start only)
        'certificate profile name': (
            TL.VALIDATE_NAME_CONTENT_CERTIFCATENAME_USERNAME, "certificate", False),

        # Curriculum
        '"try activity" section': (TL.VALIDATE_TRYACTIVITYMODULE_HEADING, "page", False),
        '"dev :: try activity 1" activity': (TL.DEV_TRY_ACTIVITY_1, "page", False),
        '"dev :: try activity 2" activity': (TL.DEV_TRY_ACTIVITY_2, "page", False),
        '"dev :: try activity 3" activity': (TL.DEV_TRY_ACTIVITY_3, "page", False),
    })

    # "should be able to see the ..." wordings that check several things or
    # act as well, so they map to a method rather than to one locator. Keys are
    # written exactly as the feature does, typos included.
    _VIEW_ACTIONS = {
        'about this cousre section with course description, course duration, course language, '
        'number of lessons and number of assessments': "verify_about_course_panel",
        'about this course section with course description, course duration, course language, '
        'number of lessons and number of assessments': "verify_about_course_panel",
        '"confirm and continue checkbox" button and clicks on the "confirm and continue checkbox" button':
            "verify_confirm_and_tick_checkbox",
        'speaker icon and radion button for each audio option and user should be able to click on '
        'the speaker icon of all 4 optionsand listen to the audio': "play_all_voice_samples",
    }

    # "the user should be navigated to the <destination> page".
    _NAVIGATION_CHECKS = {
        "home": [TL.EXPLORE_THINGS_TO_DO_HEADING, BP.HOME_BUTTON],
        "courses": [TL.COURSES_OFFERED_BY_WADHWANI_FOUNDATION_HEADING, TL.DEV_TRY_ACTIVITY_HEADING,
                    B2C.PREFERENCES_COURSESANDPROGRAMS_SECTION],
        "dev try activity - self serve course": [
            D.COURSE_TITLE_HEADING, TL.COURSE_OVERVIEW_INFO_TRIGGER, TL.ENROLL_NOW_BUTTON_ON_COURSE],
        "course overview": [
            TL.COURSE_CURRICULUM_SECTION, TL.VALIDATE_TRYACTIVITYMODULE_HEADING, TL.COURSE_CONTENT_HEADING],
    }
    # Destinations that are the redesigned course page, which renders skeleton
    # placeholders before its content.
    _COURSE_PAGE_DESTINATIONS = {"dev try activity - self serve course", "course overview"}

    _SECTION_LOCATORS = {
        "explore things to do": TL.EXPLORE_THINGS_TO_DO_HEADING,
    }

    # ------------------------------------------------------------------
    # flow selection
    # ------------------------------------------------------------------

    @classmethod
    def owns(cls, context):
        """True when the running scenario is tagged @TRY_Activity.

        Also marks this flow as the active one, which clears a stale flag left
        by an earlier course scenario in the same feature.
        """
        scenario = getattr(context, "scenario", None)
        tags = getattr(scenario, "effective_tags", None) or getattr(scenario, "tags", None) or []
        if not any(str(tag).lower() in TRY_SCENARIO_TAGS for tag in tags):
            return False
        if not cls.is_active():
            cls.activate()
        return True

    def __init__(self, page):
        super().__init__(page)
        # Activity reached by the "next activity arrow" step, so the second
        # wording of that same navigation (scenario 5's first step) is a no-op.
        self._arrived_by_next = None

    # ==================================================================
    # cross-frame helpers
    # ==================================================================

    def _search_order(self):
        """Captured activity frame, then other LTI frames, then everything else."""
        ordered = []
        captured = self._activity_target()
        if captured is not self.page:
            ordered.append(captured)
        frames = list(self.page.frames)
        ordered += [f for f in frames if "lti" in (f.url or "") and f not in ordered]
        ordered += [f for f in frames if f not in ordered]
        return ordered

    def _locate(self, locator, timeout=ACTIVITY_TIMEOUT_MS, visible=True):
        """The frame holding `locator` (visible, or just attached), or None."""
        deadline = time.monotonic() + timeout / 1000
        while True:
            for frame in self._search_order():
                try:
                    element = frame.locator(locator).first
                    if element.is_visible() if visible else element.count() > 0:
                        return frame
                except Exception:
                    continue
            if time.monotonic() >= deadline:
                return None
            self.page.wait_for_timeout(FIND_POLL_MS)

    def _find(self, locator, timeout=ACTIVITY_TIMEOUT_MS, visible=True):
        """First match of `locator` in any frame, or None."""
        frame = self._locate(locator, timeout=timeout, visible=visible)
        return None if frame is None else frame.locator(locator).first

    def _require(self, locator, description, timeout=ACTIVITY_TIMEOUT_MS, visible=True):
        element = self._find(locator, timeout=timeout, visible=visible)
        if element is None:
            raise AssertionError(f"{description} is not visible after {timeout // 1000}s")
        return element

    def _activity_click(self, locator, description, timeout=ACTIVITY_TIMEOUT_MS):
        element = self._require(locator, description, timeout=timeout)
        self.scroll_into_view(element)
        self.highlight(element)
        try:
            element.click(timeout=10000)
        except Exception:
            element.click(timeout=10000, force=True)
        print(f"Clicked {description}")

    def _activity_fill(self, locator, text, description):
        element = self._require(locator, description)
        self.scroll_into_view(element)
        self.highlight(element)
        element.fill(text)
        print(f"Entered '{text[:60]}...' in {description}" if len(text) > 60
              else f"Entered '{text}' in {description}")

    def _check_radio(self, locator, description):
        """Select a radio whose <input> may be visually hidden (Ant Design)."""
        element = self._require(locator, description, visible=False)
        try:
            element.check(force=True, timeout=5000)
        except Exception:
            element.locator("xpath=ancestor::label[1]").click(force=True, timeout=5000)
        print(f"Selected {description}")

    @staticmethod
    def _text_locator(text):
        """Deepest element whose text contains `text`."""
        literal = _xpath_literal(text)
        return (f"//*[contains(normalize-space(.),{literal})]"
                f"[not(.//*[contains(normalize-space(.),{literal})])]")

    def _activity_button_locator(self, label):
        locator = self._ACTIVITY_BUTTONS.get(_norm(label))
        if locator:
            return locator
        return f"//button[{UPPER}={_xpath_literal(label.strip().upper())}]"

    def _job_role_option_locator(self, option):
        return (self._JOB_ROLE_OPTIONS.get(_norm(option))
                or f"//span[contains(normalize-space(.),{_xpath_literal(option.strip())})]")

    @staticmethod
    def _activity_number(name):
        match = re.search(r"(\d+)\s*$", name.strip())
        number = int(match.group(1)) if match else None
        if number not in ACTIVITY_NAMES:
            raise ValueError(f"'{name}' is not one of the Try course activities: "
                             f"{', '.join(ACTIVITY_NAMES.values())}")
        return number

    def _ensure_on_course_page(self):
        """Go back to the course page unless its curriculum is already showing."""
        if self.is_visible(TL.COURSE_CURRICULUM_SECTION, timeout=3000):
            return
        self._return_to_course_content()

    # ==================================================================
    # home / courses / course page
    # ==================================================================

    def scroll_to_section(self, section):
        """Scroll the dashboard until a section heading is on screen."""
        locator = self._SECTION_LOCATORS.get(_norm(section), self._text_locator(section))
        self.wait_for_visible(locator, timeout=30000, state="attached")
        self.scroll_into_view(locator)
        self.validate_visible(locator, f"the '{section}' section", timeout=10000)
        attach_screenshot(self.page, f"'{section}' section")

    def open_programs_and_courses(self, label):
        """Be on the Programs & Courses screen.

        The B2C preference scenarios before this one already leave the user
        there, so it is only opened (Home -> the Programs & Courses card) when
        it is not on screen.
        """
        on_screen = [B2C.PREFERENCES_COURSESANDPROGRAMS_SECTION,
                     TL.COURSES_OFFERED_BY_WADHWANI_FOUNDATION_HEADING]
        if self.first_visible(on_screen, timeout=8000) is not None:
            print(f"Already on the '{label}' screen")
            attach_screenshot(self.page, f"'{label}' screen")
            return
        if not self.is_visible(B2C.PROGRAMSANDCOURSES_CARD, timeout=5000):
            self.click(BP.HOME_BUTTON, "the 'Home' button", timeout=15000)
            self.wait_for_visible(B2C.PROGRAMSANDCOURSES_CARD, timeout=30000, state="attached")
        self.scroll_into_view(B2C.PROGRAMSANDCOURSES_CARD)
        self.click(B2C.PROGRAMSANDCOURSES_CARD, f"the '{label}' card", timeout=15000)
        self.page.wait_for_timeout(3000)
        # The personalised preference popup that opens on top is left alone:
        # the next step validates and closes it.
        if self.first_visible(on_screen + [TL.PERSONALISED_PREFERENCE_CLOSE_ICON],
                              timeout=20000) is None:
            raise AssertionError(f"The '{label}' screen did not open")
        attach_screenshot(self.page, f"'{label}' screen")

    def close_personalised_preference_popup(self):
        """The personalised preference popup is up; close it with its close icon."""
        self.validate_visible(TL.PERSONALISED_PREFERENCE_CLOSE_ICON,
                              "the personalised preference popup", timeout=20000)
        attach_screenshot(self.page, "Personalised preference popup")
        self.click(TL.PERSONALISED_PREFERENCE_CLOSE_ICON,
                   "the personalised preference popup close icon", timeout=10000)
        self.page.wait_for_timeout(1500)
        if self.is_visible(TL.PERSONALISED_PREFERENCE_CLOSE_ICON, timeout=2000):
            raise AssertionError("The personalised preference popup is still open after closing it")

    def scroll_to_section_by_name(self, section):
        """Scroll down to a Programs & Courses section, found by its heading text."""
        self._wait_for_page_ready()
        heading = (f"//*[self::h1 or self::h2 or self::h3 or self::h4 or self::h5 or self::h6 or self::p]"
                   f"[contains({UPPER}, {_xpath_literal(section.strip().upper())})]")
        candidates = [heading, TL.COURSES_OFFERED_BY_WADHWANI_FOUNDATION_HEADING]
        for _ in range(2):
            element = self.first_visible(candidates, timeout=3000)
            if element is not None:
                self.scroll_into_view(element)
                self.highlight(element)
                print(f"Scrolled to the '{section}' section")
                attach_screenshot(self.page, f"'{section}' section")
                return
            self.scroll_to_bottom()
        raise AssertionError(f"The '{section}' section is not on the Programs & Courses screen")

    def scroll_to_courses(self, destination):
        """Scroll the Programs & Courses screen down to the Try course card."""
        self._wait_for_page_ready()
        self.scroll_to_bottom()
        if self.page.locator(TL.DEV_TRY_ACTIVITY_HEADING).filter(visible=True).count() == 0:
            self.scroll_carousel_to_course(self.COURSE_NAME)
        for locator in (TL.DEV_TRY_ACTIVITY_HEADING, TL.COURSES_OFFERED_BY_WADHWANI_FOUNDATION_HEADING):
            visible = self.page.locator(locator).filter(visible=True)
            if visible.count():
                self.scroll_into_view(visible.first)
                break
        self.verify_navigated_to(destination)

    def click_course(self, name):
        """Open the Try course from the catalogue carousel.

        The carousel renders clones of every card and only some are on screen,
        so the click goes to the first VISIBLE copy rather than the first match.
        """
        locator = self._COURSE_LOCATORS.get(name)
        if not locator:
            raise ValueError(f"No locator mapped for the '{name}' course")
        self._wait_for_page_ready()
        self.scroll_carousel_to_course(name)
        card = self.page.locator(locator).filter(visible=True).first
        card.wait_for(state="visible", timeout=20000)
        self.scroll_into_view(card)
        self.highlight(card)
        card.click(force=True)
        print(f"Clicked the '{name}' course")
        self.page.wait_for_timeout(3000)
        self._course_content_url = self.page.url
        attach_screenshot(self.page, f"'{name}' course opened")

    def verify_navigated_to(self, destination):
        """Assert a page rendered after a navigation click.

        '"DEV :: Try Activity 1" activity' is accepted as a destination too.
        """
        activity = re.fullmatch(r'"(.+)" activity', destination.strip())
        if activity:
            self.verify_on_activity(activity.group(1))
            return
        key = _norm(destination)
        locators = self._NAVIGATION_CHECKS.get(key)
        if locators is None:
            raise ValueError(f"No navigation check mapped for the '{destination}' page - "
                             "add it to TryActivityPage._NAVIGATION_CHECKS")
        if key in self._COURSE_PAGE_DESTINATIONS:
            self._wait_for_page_ready()
        if self.first_visible(locators, timeout=15000) is None:
            raise AssertionError(f"The {destination} page did not render")
        print(f"Navigated to the {destination} page")
        attach_screenshot(self.page, f"Navigated to the {destination} page")

    def verify_visible(self, description):
        """'the user should be able to see the ...' - an action or one locator."""
        action = self._VIEW_ACTIONS.get(_norm(description))
        if action:
            getattr(self, action)()
            return
        super().verify_visible(description)

    def verify_about_course_panel(self):
        """The About panel with description, duration, language, lessons, assessments."""
        self.open_overview_modal()
        required = {
            "About this course panel": TL.ABOUT_COURSE_PANEL,
            "course duration": TL.COURSE_DURATION,
            "course language": BP.COURSE_LANGUAGE,
            "number of lessons": BP.NUMBER_OF_LESSONS,
            "number of assessments": BP.NUMBER_OF_ASSESSMENTS,
        }
        missing = [label for label, locator in required.items()
                   if not self.is_visible(locator, timeout=10000)]
        if self.first_visible([BP.COURSE_DESCRIPTION, BP.COURSE_DESCRIPTION_FALLBACK],
                              timeout=5000) is None:
            print("Course description not found with its best-guess locators - "
                  "verify COURSE_DESCRIPTION in business_planner_locators.py")
        attach_screenshot(self.page, "About this course")
        # An un-enrolled course renders the panel inline; close only a modal.
        self.close_overview_modal()
        if missing:
            raise AssertionError(f"About this course is missing: {', '.join(missing)}")
        print("Validated the About this course section")

    def verify_enrolled(self):
        for locator in (BP.SUCCESSFULLY_ENROLLED_TEXT, BP.COURSE_PROGRESS_BAR_CONTAINER,
                        TL.COURSE_CURRICULUM_SECTION):
            if self.is_visible(locator, timeout=25000):
                attach_screenshot(self.page, f"Enrolled in the {self.COURSE_NAME} course")
                print(f"Successfully enrolled in the {self.COURSE_NAME} course")
                return
        raise AssertionError("Enrollment could not be confirmed - no success message, "
                             "progress section or curriculum")

    # ==================================================================
    # activities on the course page
    # ==================================================================

    def click_activity(self, name):
        """Click an activity's title on the course page."""
        number = self._activity_number(name)
        self._ensure_on_course_page()
        self._wait_for_page_ready()
        self.click(self._ACTIVITY_LOCATORS[number][0], f"the '{name}' activity", timeout=20000)
        self.page.wait_for_timeout(2000)
        attach_screenshot(self.page, f"Clicked the '{name}' activity")

    def start_activity(self, name, action="start"):
        """Click an activity's Start/Resume button and note the certificate modal.

        The certificate-name modal is a one-time prompt raised by the first
        activity ever started; any later start goes straight into the content.
        """
        number = self._activity_number(name)
        self._ensure_on_course_page()
        self._wait_for_page_ready()
        _, start_locator, resume_locator = self._ACTIVITY_LOCATORS[number]
        positional = resume_locator if action.lower() == "resume" else start_locator
        self.click_required(
            [TA.ACTIVITY_ACTION_BUTTON_BY_NAME.format(ACTIVITY_NAMES[number]), positional],
            f"the '{name}' {action} button", timeout=15000)
        self._activity_index = number
        self._activity_frame = None
        self._arrived_by_next = None
        self.page.wait_for_timeout(3000)

        self._certificate_popup_shown = (
            self.is_visible(TL.VALIDATE_REVIEW_PROFILE_SECTION, timeout=8000)
            or self.is_visible(TL.CONFIRM_AND_CONTINUE_BUTTON, timeout=2000))
        if self._certificate_popup_shown:
            print("Certificate name confirmation popup displayed")
            attach_screenshot(self.page, "Certificate name confirmation popup")
        else:
            self._capture_activity_frame(poll_steps=8)
            attach_screenshot(self.page, f"'{name}' opened")

    def verify_confirm_and_tick_checkbox(self):
        """Validate the modal's acknowledge checkbox and tick it.

        Confirm & Continue stays disabled until the box is ticked; the button
        itself is clicked by 'user lands on the course content screen'.
        """
        if not self._certificate_popup_shown:
            print("Certificate popup not shown for this activity - skipping the check")
            return
        self.validate_visible(TL.CONFIRM_AND_CONTINUE_CHECKBOX_BUTTON,
                              "the certificate name acknowledge checkbox", timeout=10000)
        if not self.tick_certificate_acknowledgement():
            raise AssertionError("The certificate name acknowledge checkbox could not be ticked")
        print("Ticked the certificate name acknowledge checkbox")
        attach_screenshot(self.page, "Certificate name acknowledged")

    def verify_certificate_popup(self):
        """The redesigned "Check your name for your certificate" modal is up.

        Only the first activity ever started raises it; any later start is
        reported as skipped, as in the parent class.
        """
        if not self._certificate_popup_shown:
            print("Certificate name confirmation popup is only raised by the first "
                  "activity - skipping this check for the current activity")
            return
        self.validate_visible(TL.VALIDATE_REVIEW_PROFILE_SECTION,
                              "the 'Check your name for your certificate' popup", timeout=10000)
        attach_screenshot(self.page, "Certificate profile name confirmation popup")

    def confirm_certificate_and_open_activity(self):
        """Click Confirm & Continue (when the modal is up) and land in the activity."""
        self.click_confirm_and_continue()
        if self._certificate_popup_shown and self.is_visible(BP.CONFIRM_AND_CONTINUE_BUTTON, timeout=3000):
            raise AssertionError("The certificate name popup is still open after Confirm & Continue")
        print("Landed on the activity content")

    def confirm_certificate_and_restart(self, name, action="start"):
        """Confirm the certificate popup, then click the activity's Start again.

        Confirm & Continue closes the popup and leaves the user on the course
        content screen; the activity itself is opened by a second Start click.
        """
        if self._certificate_popup_shown:
            self.tick_certificate_acknowledgement()
            self.click(TL.CONFIRM_AND_CONTINUE_BUTTON, "the 'Confirm & Continue' button",
                       timeout=10000)
            self.page.wait_for_timeout(3000)
            if self.is_visible(TL.VALIDATE_REVIEW_PROFILE_SECTION, timeout=3000):
                raise AssertionError("The certificate name popup is still open after Confirm & Continue")
        else:
            print("Certificate popup was not shown - nothing to confirm")
        attach_screenshot(self.page, "Back on the course content screen")
        self.start_activity(name, action)

    def land_on_activity_content(self, name):
        """The activity's first screen (the job role options) is showing.

        Clicks the activity's own Start first when it opens on an intro screen.
        """
        self._activity_index = self._activity_number(name)
        job_roles = f"{TL.PICK_A_RENDOM_JOB_ROLE_FOR_ME_BUTTON}|{TL.LET_ME_ENTER_MY_JOB_ROLE_BUTTON}"
        if self._find(job_roles, timeout=10000) is None:
            start = self._activity_button_locator("Start")
            if self._find(start, timeout=5000) is not None:
                self._activity_click(start, "the activity's 'Start' button")
        self._require(job_roles, f"The '{name}' activity content")
        print(f"On the '{name}' activity content screen")
        attach_screenshot(self.page, f"'{name}' activity content")

    def verify_on_activity(self, name):
        """The activity's name is on screen - on its own page or inside its frame."""
        self._activity_index = self._activity_number(name)
        locator = f"//*[normalize-space(text())={_xpath_literal(name)}]"
        self._require(locator, f"The '{name}' activity")
        print(f"On the '{name}' activity")
        attach_screenshot(self.page, f"'{name}' activity")

    def click_button(self, label):
        """Route 'the user clicks on the "X" button' for the Try flow."""
        activity = _ACTIVITY_ACTION_LABEL.match(label)
        if activity:
            self.start_activity(activity.group("activity"), activity.group("action").lower())
            return
        option = _OPTION_THEN_BUTTON_LABEL.match(label)
        if option:
            self.choose_job_role(option.group("option"))
            self.click_activity_button(option.group("button"))
            return
        if label in self._INHERITED_BUTTONS:
            super().click_button(label)
            return
        self.click_activity_button(label)

    # ==================================================================
    # inside an activity - shared
    # ==================================================================

    def click_activity_button(self, label, timeout=ACTIVITY_TIMEOUT_MS):
        self._activity_click(self._activity_button_locator(label), f"the '{label}' button",
                             timeout=timeout)
        self.page.wait_for_timeout(1500)

    def verify_activity_button(self, label):
        self._require(self._activity_button_locator(label), f"The '{label}' button")
        print(f"Validated the '{label}' button")

    def go_back_to_course(self):
        """Leave the activity through its back arrow and land on the course page."""
        self._activity_click(self._BACK_ARROW, "the Try activity back arrow")
        self.page.wait_for_timeout(3000)
        self._activity_frame = None
        self._wait_for_page_ready()
        if not self.is_visible(TL.COURSE_CURRICULUM_SECTION, timeout=15000):
            self._return_to_course_content()
        self.validate_visible(TL.COURSE_CURRICULUM_SECTION, "the course content page", timeout=20000)
        attach_screenshot(self.page, "Back on the course content page")

    def _click_next_activity_arrow(self, next_name):
        """Click the "->" under the activity panel; True when it led to `next_name`.

        Each candidate is clicked only if it is enabled, and the click only
        counts when the next activity is then the selected one in the
        right-hand list or its title is on screen.
        """
        arrived = (f"//*[normalize-space(text())={_xpath_literal(next_name)}]"
                   f"[ancestor::*[contains(@class,'active') or contains(@class,'selected')]]")
        for candidate in D.NEXT_ACTIVITY_ARROW_CANDIDATES:
            element = self._find(candidate, timeout=3000)
            if element is None:
                continue
            try:
                if not element.is_enabled():
                    continue
            except Exception:
                pass
            print(f"Next-activity arrow matched: {candidate}")
            self.scroll_into_view(element)
            self.highlight(element)
            try:
                element.click(timeout=10000)
            except Exception:
                element.click(timeout=10000, force=True)
            print("Clicked the next activity arrow")
            self.page.wait_for_timeout(4000)
            if (self._find(arrived, timeout=8000) is not None
                    or self._find(self._heading_locator_for_activity(next_name), timeout=4000) is not None):
                return True
            print("The arrow click did not open the next activity - trying the next candidate")
        return False

    def _heading_locator_for_activity(self, name):
        """A content marker of each activity's first screen."""
        number = self._activity_number(name)
        if number == 2:
            return self._heading_locator("Try using AI to generate Audio")
        if number == 3:
            return TL.GENERATE_IMAGE_INPUT_FIELD
        return f"{TL.PICK_A_RENDOM_JOB_ROLE_FOR_ME_BUTTON}|{TL.LET_ME_ENTER_MY_JOB_ROLE_BUTTON}"

    def _log_arrow_buttons(self):
        """Print the icon-only buttons' HTML so the arrow's XPath can be read off the report."""
        script = """() => [...document.querySelectorAll('button')]
            .filter(b => !b.innerText.trim() && b.offsetParent !== null)
            .slice(-6).map(b => b.outerHTML.slice(0, 400))"""
        for frame in self._search_order():
            try:
                buttons = frame.evaluate(script)
            except Exception:
                continue
            for html in buttons:
                print(f"Icon-only button in {frame.url[:80]}: {html}")

    def go_to_next_activity(self):
        """Move from the current activity to the next one.

        Uses the activity page's next arrow when there is one, otherwise opens
        the next activity from the course page. Called twice in a row by the
        feature (end of one scenario, start of the next) - the second call is a
        no-op.
        """
        if self._arrived_by_next is not None and self._arrived_by_next == self._activity_index:
            print(f"Already on '{ACTIVITY_NAMES[self._activity_index]}' - nothing to do")
            return
        target = self._activity_index + 1
        if target not in ACTIVITY_NAMES:
            raise AssertionError(f"There is no activity after "
                                 f"'{ACTIVITY_NAMES.get(self._activity_index)}'")
        name = ACTIVITY_NAMES[target]
        if self._click_next_activity_arrow(name):
            self.page.wait_for_timeout(4000)
            self._activity_frame = None
            self._capture_activity_frame(poll_steps=8)
        else:
            self._log_arrow_buttons()
            print(f"No next-activity arrow found - opening '{name}' from the course page")
            self.start_activity(name, "start")
        self._activity_index = target
        self._arrived_by_next = target
        attach_screenshot(self.page, f"Moved to '{name}'")

    # ==================================================================
    # Activity 1 - job role + prompt
    # ==================================================================

    def open_activity_and_click(self, name, button):
        """On the activity, click its own Start (skipped if already past it)."""
        self.verify_on_activity(name)
        job_roles = f"{TL.PICK_A_RENDOM_JOB_ROLE_FOR_ME_BUTTON}|{TL.LET_ME_ENTER_MY_JOB_ROLE_BUTTON}"
        if self._find(job_roles, timeout=3000) is not None:
            print("The activity is already on its job role screen - no Start to click")
            return
        self.click_activity_button(button)

    def verify_job_role_options(self, first, second):
        for option in (first, second):
            self._require(self._job_role_option_locator(option), f"The '{option}' option")
        print(f"Validated the '{first}' and '{second}' options")
        attach_screenshot(self.page, "Job role options")

    def choose_job_role(self, option):
        self._activity_click(self._job_role_option_locator(option), f"the '{option}' option")
        self.page.wait_for_timeout(1000)

    def enter_job_role(self, job_role):
        self._activity_fill(TL.CHOOSE_A_JOB_ROLE_INPUT_FIELD, job_role, "the job role field")
        self.click_activity_button("Submit")

    def enter_prompt_and_submit(self, prompt):
        self._activity_fill(TL.TRY_WRITING_A_PROMPT_INPUT_FIELD, prompt, "the prompt field")
        self.click_activity_button("Submit")

    def wait_for_feedback_with(self, button):
        """Wait for the AI feedback screen, recognised by its `button`."""
        self._require(self._activity_button_locator(button),
                      f"The feedback screen's '{button}' button", timeout=AI_RESPONSE_TIMEOUT_MS)
        print(f"Feedback screen shown with the '{button}' button")
        attach_screenshot(self.page, "Feedback screen")

    def try_again_then_back(self, button):
        self.click_activity_button(button)
        self.page.wait_for_timeout(2000)
        self.go_back_to_course()

    def resume_activity(self, back_to, resume_name):
        """Back on the course page, check the activity is listed and Resume it."""
        self._ensure_on_course_page()
        self._wait_for_page_ready()
        self.validate_visible(self._ACTIVITY_LOCATORS[self._activity_number(back_to)][0],
                              f"the '{back_to}' activity", timeout=20000)
        self.start_activity(resume_name, "resume")
        job_roles = f"{TL.PICK_A_RENDOM_JOB_ROLE_FOR_ME_BUTTON}|{TL.LET_ME_ENTER_MY_JOB_ROLE_BUTTON}"
        if self._find(job_roles, timeout=8000) is None:
            start = self._activity_button_locator("Start")
            if self._find(start, timeout=5000) is not None:
                self._activity_click(start, "the activity's 'Start' button")

    # ==================================================================
    # Activity 2 - AI audio
    # ==================================================================

    @staticmethod
    def _heading_locator(text):
        """A heading matching `text`, case-insensitively.

        Also accepts a heading the requested text STARTS with, because the
        feature can describe a screen with a few extra words: it says "Try using
        AI to generate audio content" for the heading "Try using AI to generate
        Audio".
        """
        wanted = _xpath_literal(_norm(text).upper())
        tags = "self::h1 or self::h2 or self::h3 or self::h4 or self::h5 or self::h6 or self::p or self::span"
        return (f"//*[{tags}][string-length(normalize-space(.)) > 8]"
                f"[contains({UPPER}, {wanted}) or starts-with({wanted}, {UPPER})]")

    def verify_heading_and_radio_options(self, heading, count):
        frame = self._locate(self._heading_locator(heading))
        if frame is None:
            raise AssertionError(f"The '{heading}' page is not visible")
        found = frame.locator(D.RADIO_OPTIONS).count()
        attach_screenshot(self.page, f"'{heading}'")
        assert found == count, f"Expected {count} radio options on '{heading}', found {found}"
        print(f"Validated '{heading}' with {count} radio options")

    def select_second_option_and_continue(self, button):
        self._check_radio(TL.SECOND_RADION_BUTTON, "the second radio option")
        self.click_activity_button(button)

    def verify_voice_options(self, count):
        frame = self._locate(D.AUDIO_VOICE_OPTIONS, visible=False)
        found = 0 if frame is None else frame.locator(D.AUDIO_VOICE_OPTIONS).count()
        attach_screenshot(self.page, "Select audio voice screen")
        assert found == count, f"Expected {count} audio voice options, found {found}"
        print(f"Validated {count} audio voice options")

    def play_all_voice_samples(self):
        """Every voice option has a radio and a speaker icon; play each sample."""
        frame = self._locate(D.ALL_SPEAKER_ICONS)
        if frame is None:
            raise AssertionError("No speaker icons on the select audio voice screen")
        speakers = frame.locator(D.ALL_SPEAKER_ICONS)
        speaker_count = speakers.count()
        voice_count = frame.locator(D.AUDIO_VOICE_OPTIONS).count()
        assert speaker_count >= voice_count > 0, (
            f"Expected a speaker icon for each of the {voice_count} voice options, "
            f"found {speaker_count}")
        for index in range(speaker_count):
            speaker = speakers.nth(index)
            self.scroll_into_view(speaker)
            self.highlight(speaker)
            speaker.click(force=True)
            print(f"Played voice sample {index + 1} of {speaker_count}")
            self.page.wait_for_timeout(2500)
        attach_screenshot(self.page, "Played every voice sample")

    def select_third_voice_and_submit(self, button):
        self._check_radio(TL.THIRD_AUDIO_OPTION, "the third audio option")
        self.click_activity_button(button)

    def wait_for_feedback_section(self):
        self._require(TL.FEEDBACK_SECTION, "The feedback section", timeout=AI_RESPONSE_TIMEOUT_MS)
        print("Validated the feedback section")
        attach_screenshot(self.page, "Feedback section")

    def generate_audio(self, button):
        self.click_activity_button(button)
        self._require(TL.AUDIO_PLAY_ICON, "The generated audio's play icon",
                      timeout=AI_RESPONSE_TIMEOUT_MS)
        print("Generated audio is ready")
        attach_screenshot(self.page, "Generated audio")

    def play_generated_audio(self):
        self._activity_click(TL.AUDIO_PLAY_ICON, "the generated audio's play icon")
        self.page.wait_for_timeout(5000)

    def verify_rating_options(self):
        self._require(TL.THMUPS_UP_BUTTON, "The thumbs up option")
        self._require(TL.THMUPS_DOWN_BUTTON, "The thumbs down option")
        print("Validated the thumbs up and thumbs down options")
        attach_screenshot(self.page, "Rating options")

    def click_thumbs_up(self):
        self._activity_click(TL.THMUPS_UP_BUTTON, "the thumbs up option")
        self.page.wait_for_timeout(2000)

    def verify_completion_popup(self, button):
        self._require(self._activity_button_locator(button), f"The popup's '{button}' button",
                      timeout=AI_RESPONSE_TIMEOUT_MS)
        if self._find(D.COMPLETION_TICK_ICON, timeout=3000) is None:
            print("Tick mark not found with its best-guess locator - "
                  "verify _TryDerived.COMPLETION_TICK_ICON in try_activity_page.py")
        print("Completion popup displayed")
        attach_screenshot(self.page, "Completion popup")

    def click_finish(self, button):
        self.click_activity_button(button)
        self.page.wait_for_timeout(4000)
        self._activity_frame = None

    # ==================================================================
    # Activity 3 - AI image prompt
    # ==================================================================

    def land_on_activity(self, name):
        """Be on the activity's content, opening it from the course page if needed."""
        number = self._activity_number(name)
        self._activity_index = number
        ready = TL.GENERATE_IMAGE_INPUT_FIELD if number == 3 else (
            f"//*[normalize-space(text())={_xpath_literal(name)}]")
        if self._find(ready, timeout=10000) is not None:
            print(f"Already on '{name}'")
            return
        self.start_activity(name, "start")
        if self._find(ready, timeout=10000) is None:
            start = self._activity_button_locator("Start")
            if self._find(start, timeout=5000) is not None:
                self._activity_click(start, "the activity's 'Start' button")
        self._require(ready, f"The '{name}' activity content")
        attach_screenshot(self.page, f"On '{name}'")

    def verify_generate_image_section(self, section):
        self._require(TL.GENERATE_IMAGE_INPUT_FIELD, "The generate image input field")
        if self._find(self._text_locator(section), timeout=5000) is None:
            print(f"'{section}' heading text not found - the input field is present")
        print(f"Validated the '{section}' section")
        attach_screenshot(self.page, f"'{section}' section")

    def enter_image_prompt(self, prompt):
        self._activity_fill(TL.GENERATE_IMAGE_INPUT_FIELD, prompt, "the generate image prompt field")

    def evaluate_prompt(self, button):
        self.click_activity_button(button)
        self._require(f"{TL.FEEDBACK_SECTION}|{TL.TRY_AGAIN_BUTTON}", "The prompt evaluation",
                      timeout=AI_RESPONSE_TIMEOUT_MS)
        print("Prompt evaluation received")
        attach_screenshot(self.page, "Prompt evaluation")

    def back_to_course_from_feedback(self):
        self._require(f"{TL.FEEDBACK_SECTION}|{TL.TRY_AGAIN_BUTTON}", "The feedback screen")
        self.go_back_to_course()

    def verify_all_activities_completed(self, count):
        """Every activity card carries its green completed tick."""
        names = [ACTIVITY_NAMES[number] for number in range(1, count + 1)]

        def missing_ticks():
            return [name for name in names
                    if not self.is_visible(TA.ACTIVITY_TICK_BY_NAME.format(name), timeout=10000)]

        missing = missing_ticks()
        if missing:
            # The statuses can need a fresh load of the course page.
            self._return_to_course_content()
            missing = missing_ticks()
        attach_screenshot(self.page, "Activity completion status")
        if missing:
            raise AssertionError(f"No completed tick for: {', '.join(missing)}")
        print(f"All {count} activities show the completed tick")
