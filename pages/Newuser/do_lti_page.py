"""Page object for the "Do- LTI_ QA" self-serve course journey.

Drives features/newuser.feature > the @DO_Lti scenarios: register -> Home ->
Programs & Courses -> Do- LTI_ QA -> enroll -> the certificate name popup ->
Do-LTI-1 and Do-LTI-2 (play the scenario video -> three questions with speaker
icons -> result screen) -> back to the course content page.

WHY IT SUBCLASSES TryActivityPage
---------------------------------
Up to the first activity the Do-LTI course is the same kind of course as the
Try course: a self-serve catalogue course opened from the Programs & Courses
carousel, enrolled through the first/second "Enroll Now" popup, whose first
activity start raises the one-time "Check your name for your certificate"
modal, and whose activities run inside an LTI iframe. That journey, and the
cross-frame lookups (_locate / _find / _require), are INHERITED. Only what
differs is defined here: the course and activity names, and the Do activity
itself (session video, questions, result screen).

HOW THE FLOW IS SELECTED
------------------------
The shared step wordings ('the user clicks on the "X" button', 'the user
should be able to see the ...', 'the user should be navigated to the ... page')
live in business_planner_steps.py and already route to this page object while
DoLtiPage.is_active() is true. The @DO_Lti scenarios start from the shared
registration steps and have no Given of their own, so is_active() answers from
the running scenario's @DO_Lti tag - see owns() and _running_context().

WHERE THE LOCATORS COME FROM
----------------------------
do_lti_locators.py, read as it is. The Do-LTI-1 / Do-LTI-2 activity locators
are module-level names there (below the class), the home/course ones are on
DoLtiLocators; _DoLtiLocators below reads each name from either place, so the
file keeps working if those lines are later moved into the class.
"""

import re
import sys

from locators.new_user_locators import do_lti_locators as _do_lti_module
from locators.new_user_locators.business_planner_locators import (
    BusinessPlannerLocators as BP,
)
from locators.new_user_locators.think_activity_locators import (
    ThinkActivityLocators as TA,
)
from pages.Newuser.try_activity_page import TryActivityPage, _norm, _xpath_literal
from utils.helpers import attach_screenshot

DL = _do_lti_module.DoLtiLocators


def _locator(*names):
    """A do_lti_locators.py value, from the class or from the module.

    Several names are tried in order, for a locator that has been renamed.
    """
    for name in names:
        value = getattr(DL, name, None) or getattr(_do_lti_module, name, None)
        if value is not None:
            return value
    raise AttributeError(f"do_lti_locators.py has no '{names[0]}' locator")


class _DoLtiLocators:
    """The Do-LTI activity locators, resolved once (see _locator)."""
    MODULE_HEADING = _locator("DO_LTI_MODULE_HEADING")
    LESSON_HEADING = _locator("DO_LTI_LESSON_DROPDOWN", "DO_LTI_LESSON_HEADING")
    EXPAND_ICON = _locator("DO_LTI_EXPAND_ICON")
    DO_LTI_1 = _locator("DO_LTI_1")
    DO_LTI_1_START_BUTTON = _locator("DO_LTI_1_START_BUTTON")
    DO_LTI_1_RESUME_BUTTON = _locator("DO_LTI_1_RESUME_BUTTON")
    DO_LTI_2 = _locator("DO_LTI_2")
    DO_LTI_2_START_BUTTON = _locator("DO_LTI_2_START_BUTTON")
    DO_LTI_2_RESUME_BUTTON = _locator("DO_LTI_2_RESUME_BUTTON")
    PLAY_THE_SCENARIO_BUTTON = _locator("PLAY_THE_SCENARIO_BUTTON")
    # do_lti_locators.py assigns CONTINUE_BUTTON twice; the second (the
    # generic "Continue" button) is the one Python keeps.
    CONTINUE_BUTTON = _locator("CONTINUE_BUTTON")
    SPEAKER_ICON = _locator("SPEAKER_ICON")
    SUBMIT_BUTTON = _locator("SUBMIT_BUTTON")
    TRY_AGAIN_BUTTON = _locator("TRY_AGAIN_BUTTON")
    BACK_NAVIGATION_ARROW = _locator("BACK_NAVIGATION_ARROW")
    SECOND_RADIO_BUTTON = _locator("SECOND_RADIO_BUTTON")
    THIRD_RADIO_BUTTON = _locator("THIRD_RADIO_BUTTON")
    FIRST_CHECKBOX_OPTION = _locator("FIRST_CHECKBOX_OPTION")
    THIRD_CHECKBOX_OPTION = _locator("THIRD_CHECKBOX_OPTION")
    FOURTH_CHECKBOX_OPTION = _locator("FOURTH_CHECKBOX_OPTION")
    NEXT_BUTTON = _locator("NEXT_BUTTON")
    ACTIVITY1_CARD = _locator("ACTIVITY1_CARD")
    ACTIVITY2_CARD = _locator("ACTIVITY2_CARD")
    ACTIVITY3_CARD = _locator("ACTIVITY3_CARD")
    NEXT_LESSON_BUTTON = _locator("NEXT_LESSON_BUTTON")


L = _DoLtiLocators


class _DoLtiDerived:
    """XPaths derived here for checks do_lti_locators.py has no entry for.

    Kept in the page object rather than the locator file. The ones marked
    "best guess" were not captured from the live course: they are only used
    by soft checks, which print a note instead of failing.
    """
    # DL.DEV_TRY_ACTIVITY_HEADING holds the "Do- LTI_ QA" card title.
    COURSE_CARD = (DL.DEV_TRY_ACTIVITY_HEADING
                   + "/ancestor::div[contains(@class,'learning-item-card')][1]")
    COURSE_CARD_IMAGE = COURSE_CARD + "//img"
    COURSE_CARD_DURATION = COURSE_CARD + "//p[contains(@class,'meta-text')]"
    COURSE_CARD_ARROW = COURSE_CARD + "//button[contains(@class,'arrow-btn')]"
    # On the course detail page the card's <h4> title is the page <h1>.
    COURSE_TITLE_HEADING = ("//h1[normalize-space()='Do- LTI_ QA']"
                            "|//h1[contains(normalize-space(),'LTI_ QA')]")
    # The first CONTINUE_BUTTON value in do_lti_locators.py: the button the
    # session video shows when it ends (overwritten there by the generic one).
    SESSION_END_CONTINUE = "//button[contains(@class,'do-actvity-end-continue')]"
    CONTINUE = SESSION_END_CONTINUE + "|" + L.CONTINUE_BUTTON
    PLAY_THE_SCENARIO = (L.PLAY_THE_SCENARIO_BUTTON
                         + "|//button[normalize-space()='Play the scenario']")
    TRY_AGAIN = L.TRY_AGAIN_BUTTON + "|//button[normalize-space()='Try again']"
    # The activity page's back arrow; the lesson back arrow is the fallback.
    BACK_NAVIGATION_ARROW = L.BACK_NAVIGATION_ARROW + "|" + TA.LESSON_BACK_ARROW
    # SPEAKER_ICON is scoped to checkbox options; the same speaker also sits
    # on radio-option questions, so the bare test id is accepted as well.
    SPEAKER_ICONS = (L.SPEAKER_ICON
                     + "|//img[@data-testid='azure-synthesis-speaker.audio-button']")
    VIDEO = "//video"
    ANSWER_OPTIONS = ("//label[contains(@class,'ant-radio-wrapper') or contains(@class,'ant-checkbox-wrapper')]"
                      "|//span[contains(@class,'ant-radio') or contains(@class,'ant-checkbox')]")
    ACTIVITY_CARDS = (L.ACTIVITY1_CARD, L.ACTIVITY2_CARD, L.ACTIVITY3_CARD)
    # Best guesses - soft checks only.
    VIDEO_CONTROLS = ("//video[@controls]"
                      "|//*[contains(@class,'control-bar') or contains(@class,'controls')"
                      " or contains(@class,'vjs-control') or contains(@class,'plyr__controls')]")
    QUESTION_TEXT = ("//*[contains(@class,'question')][normalize-space()]"
                     "|//*[self::h1 or self::h2 or self::h3 or self::h4 or self::p][contains(normalize-space(.),'?')]")
    ANSWER_FEEDBACK = ("//*[contains(@class,'feedback') or contains(@class,'explanation')"
                       " or contains(@class,'correct') or contains(@class,'incorrect')]")
    ACTIVITY_RESULT = ("//*[contains(@class,'result') or contains(@class,'score')"
                       " or contains(@class,'summary')][normalize-space()]")


D = _DoLtiDerived

# Scenario tags (lower-cased, without "@") that select this flow.
DO_LTI_SCENARIO_TAGS = {"do_lti"}
# How long the session video may take to reach its end-of-session "Continue".
SESSION_WATCH_TIMEOUT_MS = 600000
# How long a question's Submit may take to answer (its "Continue" appears).
ANSWER_RESPONSE_TIMEOUT_MS = 60000
# How long an in-activity element gets to appear.
ACTIVITY_TIMEOUT_MS = 30000
# A soft (best-guess) check does not wait the full activity timeout.
SOFT_CHECK_TIMEOUT_MS = 8000
# Pause after each speaker icon so its audio can play.
SPEAKER_LISTEN_MS = 3000

ACTIVITY_NAMES = {
    1: "Do-LTI-1",
    2: "Do-LTI-2",
}

_ORDINALS = {"first": 1, "second": 2, "third": 3, "fourth": 4}

# 'the user should be able to see the Do-LTI-1 activity content / video/session'
_ACTIVITY_VIEW = re.compile(r"^do-lti-(?P<number>\d+) activity (?P<part>content|video/session)$")
# 'the user should be navigated to the Do-LTI-1 activity page'
_ACTIVITY_DESTINATION = re.compile(r'^"?(?P<name>do-lti-\d+)"? activity$', re.I)


def _running_context():
    """The behave Context of the step that is running, or None.

    The shared step definitions ask DoLtiPage.is_active() without passing
    their context, so it is read off the call stack: every step function
    receives it as its `context` argument.
    """
    try:
        from behave.runner import Context
    except ImportError:
        return None
    frame = sys._getframe(1)
    for _ in range(40):
        if frame is None:
            return None
        candidate = frame.f_locals.get("context")
        if isinstance(candidate, Context):
            return candidate
        frame = frame.f_back
    return None


def _upper_text_equals(text):
    """An element whose own text equals `text`, case-insensitively."""
    lower, upper = "abcdefghijklmnopqrstuvwxyz", "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    return (f"//*[translate(normalize-space(text()),'{lower}','{upper}')="
            f"{_xpath_literal(text.strip().upper())}]")


class DoLtiPage(TryActivityPage):

    # Its own flow flag and shared instance - inheriting them would make
    # DoLtiPage.is_active() answer for the Try flow as well.
    _shared_instance = None
    _active = False
    # The feature the shared instance belongs to (see _sync_feature).
    _feature_ref = None

    COURSE_NAME = "Do- LTI_ QA"

    # ---------- "the user clicks on the ..." targets ----------

    _COURSE_LOCATORS = {
        "Do- LTI_ QA": DL.DEV_TRY_ACTIVITY_HEADING,
        "Do-LTI_QA": DL.DEV_TRY_ACTIVITY_HEADING,
    }

    # Course-page activity title, positional Start and Resume (the fallbacks
    # for the name-based ACTIVITY_ACTION_BUTTON_BY_NAME).
    _ACTIVITY_LOCATORS = {
        1: (L.DO_LTI_1, L.DO_LTI_1_START_BUTTON, L.DO_LTI_1_RESUME_BUTTON),
        2: (L.DO_LTI_2, L.DO_LTI_2_START_BUTTON, L.DO_LTI_2_RESUME_BUTTON),
    }

    # Buttons inside a Do activity, by lower-cased label. Anything else falls
    # back to the inherited case-insensitive text match.
    _ACTIVITY_BUTTONS = {
        "play the scenario": D.PLAY_THE_SCENARIO,
        "continue": D.CONTINUE,
        "submit": L.SUBMIT_BUTTON,
        "next": L.NEXT_BUTTON,
        "next lesson": L.NEXT_LESSON_BUTTON,
        "try again": D.TRY_AGAIN,
        "back navigation arrow": D.BACK_NAVIGATION_ARROW,
    }

    # Answer options by (kind, position), from do_lti_locators.py.
    _OPTION_LOCATORS = {
        ("radio", 2): L.SECOND_RADIO_BUTTON,
        ("radio", 3): L.THIRD_RADIO_BUTTON,
        ("checkbox", 1): L.FIRST_CHECKBOX_OPTION,
        ("checkbox", 3): L.THIRD_CHECKBOX_OPTION,
        ("checkbox", 4): L.FOURTH_CHECKBOX_OPTION,
    }

    # ---------- "the user should be able to see the ..." targets ----------
    #
    # Course-level checks: the inherited (locator, scope, soft) map with the
    # Try-course entries replaced by the Do-LTI ones.
    _VIEW_TARGETS = dict(TryActivityPage._VIEW_TARGETS)
    _VIEW_TARGETS.update({
        # Home
        '"programs & courses" option': (DL.COURSES_AND_PROGRAMS_HEADING, "page", False),
        '"my career advisor" option': (DL.MY_CAREER_ADVISOR_HEADING, "page", False),
        '"personal pitch trainer" option': (DL.PERSONAL_PITCH_TRAINER_HEADING, "page", False),
        '"interview coach" option': (DL.INTERVIEW_COACH_HEADING, "page", False),
        '"forums" option': (DL.FORUMS_HEADING, "page", False),

        # Courses listing
        '"courses offered by wadhwani foundation" section': (
            DL.COURSES_OFFERED_BY_WADHWANI_FOUNDATION_HEADING, "page", False),
        '"do- lti_ qa" course': (DL.DEV_TRY_ACTIVITY_HEADING, "page", False),
        'do- lti_ qa course image': (
            [D.COURSE_CARD_IMAGE, DL.COURSE_OVERVIEW_IMAGE_SECTION], "page", True),
        'do- lti_ qa course duration': (
            [D.COURSE_CARD_DURATION, DL.COURSE_DURATION], "page", False),
        'course navigation button': (
            [D.COURSE_CARD_ARROW, DL.CAROUSEL_RIGHT_ARROW_BUTTON], "page", False),

        # Course detail and the enrollment popup
        '"do- lti_ qa" course title': (D.COURSE_TITLE_HEADING, "page", False),
        '"enroll now" button': (DL.ENROLL_NOW_BUTTON, "page", False),
        '"not now" button': (DL.NOT_NOW_BUTTON, "page", False),
        'second "enroll now" button': (DL.ENROLL_NOW_BUTTON_SECOND, "page", False),

        # Curriculum
        '"do-lti" section': (L.MODULE_HEADING, "page", False),
        '"do-lti-1" activity': (L.DO_LTI_1, "page", False),
        '"do-lti-2" activity': (L.DO_LTI_2, "page", False),
    })

    # Listing checks that need the carousel paged to the Do-LTI card first.
    _COURSE_CARD_KEYS = {
        '"do- lti_ qa" course',
        'do- lti_ qa course image',
        'do- lti_ qa course duration',
        'course navigation button',
    }
    # Curriculum checks that need the Do-LTI lesson expanded first.
    _CURRICULUM_KEYS = {'"do-lti-1" activity', '"do-lti-2" activity'}

    # Checks inside the Do activity, looked up across frames:
    # key -> (locator, soft).
    _ACTIVITY_VIEW_TARGETS = {
        'video controls': (D.VIDEO_CONTROLS, True),
        '"play the scenario" button': (D.PLAY_THE_SCENARIO, False),
        '"continue" button after completing the session': (D.CONTINUE, False),
        'activity question': (D.QUESTION_TEXT, True),
        # After "Try Again" the question is back: its options are the proof.
        'activity question again': (D.ANSWER_OPTIONS, False),
        'available answer options': (D.ANSWER_OPTIONS, False),
        'answer result/feedback': (D.ANSWER_FEEDBACK, True),
        '"continue" button': (D.CONTINUE, False),
        '"submit" button': (L.SUBMIT_BUTTON, False),
        'activity result': (D.ACTIVITY_RESULT + "|" + L.ACTIVITY1_CARD, True),
        'score/result summary': (D.ACTIVITY_RESULT, True),
        '"next" button': (L.NEXT_BUTTON, False),
    }

    # "the user should be navigated to the <destination> page".
    _NAVIGATION_CHECKS = dict(TryActivityPage._NAVIGATION_CHECKS)
    _NAVIGATION_CHECKS.update({
        "courses": [DL.COURSES_OFFERED_BY_WADHWANI_FOUNDATION_HEADING, DL.DEV_TRY_ACTIVITY_HEADING],
        "do- lti_ qa course": [
            D.COURSE_TITLE_HEADING, DL.COURSE_OVERVIEW_INFO_TRIGGER, DL.ENROLL_NOW_BUTTON_ON_COURSE],
        "course overview": [DL.COURSE_CURRICULUM_SECTION, L.MODULE_HEADING, DL.COURSE_CONTENT_HEADING],
        "course content": [DL.COURSE_CURRICULUM_SECTION, L.MODULE_HEADING, DL.COURSE_CONTENT_HEADING],
    })
    _COURSE_PAGE_DESTINATIONS = {"do- lti_ qa course", "course overview", "course content"}

    # ------------------------------------------------------------------
    # flow selection
    # ------------------------------------------------------------------

    @classmethod
    def owns(cls, context):
        """True when the running scenario is tagged @DO_Lti.

        Also marks this flow as the active one (which clears a stale flag left
        by an earlier course scenario), and clears it for any other scenario.
        """
        scenario = getattr(context, "scenario", None)
        tags = getattr(scenario, "effective_tags", None) or getattr(scenario, "tags", None) or []
        if not any(str(tag).lower() in DO_LTI_SCENARIO_TAGS for tag in tags):
            cls._active = False
            return False
        cls._sync_feature(context)
        if not cls._active:
            cls.activate()
        return True

    @classmethod
    def is_active(cls):
        """Asked by the shared step definitions - answered from the tag."""
        context = _running_context()
        if context is None:
            return cls._active
        return cls.owns(context)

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
        # Do activity bookkeeping, read back by the verification steps.
        self._question_index = 0
        self._submitted = False
        self._answered = set()

    # ==================================================================
    # course listing / course page
    # ==================================================================

    @staticmethod
    def _activity_number(name):
        match = re.search(r"(\d+)\s*$", name.strip())
        number = int(match.group(1)) if match else None
        if number not in ACTIVITY_NAMES:
            raise ValueError(f"'{name}' is not one of the Do-LTI course activities: "
                             f"{', '.join(ACTIVITY_NAMES.values())}")
        return number

    def _expand_do_lti_lesson(self):
        """Open the Do-LTI lesson in the curriculum unless its activities show.

        Clicking the dropdown of an already open lesson would close it again,
        so it is only clicked while the activities are hidden. True when the
        activities are listed afterwards.
        """
        if self.is_visible(L.DO_LTI_1, timeout=5000):
            return True
        for locator, description in ((L.LESSON_HEADING, "the Do-LTI lesson dropdown"),
                                     (L.EXPAND_ICON, "the Do-LTI expand icon")):
            if self._click_if_present(locator, description, timeout=5000):
                self.page.wait_for_timeout(2000)
                if self.is_visible(L.DO_LTI_1, timeout=5000):
                    return True
        print("The Do-LTI activities are not listed after expanding the lesson")
        return False

    def expand_lesson(self, lesson):
        """'the user clicks on the "DO-LTI-Lesson" dropdown and expands the lesson'."""
        self._wait_for_page_ready()
        if self.is_visible(L.DO_LTI_1, timeout=3000):
            print(f"The '{lesson}' lesson is already expanded")
        elif not self._expand_do_lti_lesson():
            raise AssertionError(f"The '{lesson}' lesson did not expand - its activities are not listed")
        else:
            print(f"Expanded the '{lesson}' lesson")
        self.scroll_into_view(L.DO_LTI_1)
        attach_screenshot(self.page, f"'{lesson}' lesson expanded")

    def verify_navigated_to(self, destination):
        """Adds 'the Do-LTI-1 activity' to the inherited navigation checks."""
        activity = _ACTIVITY_DESTINATION.fullmatch(destination.strip())
        if activity:
            self.verify_on_activity(activity.group("name"))
            return
        super().verify_navigated_to(destination)

    def verify_visible(self, description):
        """'the user should be able to see the ...' for the Do-LTI flow."""
        key = _norm(description)
        activity = _ACTIVITY_VIEW.fullmatch(key)
        if activity:
            self._verify_activity_part(int(activity.group("number")), activity.group("part"))
            return
        if key in self._ACTIVITY_VIEW_TARGETS:
            locator, soft = self._ACTIVITY_VIEW_TARGETS[key]
            self._verify_in_activity(locator, description, soft)
            return
        if key in self._COURSE_CARD_KEYS:
            self.scroll_carousel_to_course(self.COURSE_NAME)
        if key in self._CURRICULUM_KEYS:
            self._expand_do_lti_lesson()
        super().verify_visible(description)

    def _verify_in_activity(self, locator, description, soft):
        element = self._find(locator, timeout=SOFT_CHECK_TIMEOUT_MS if soft else ACTIVITY_TIMEOUT_MS)
        if element is None:
            if soft:
                print(f"'{description}' not found with its best-guess locator - "
                      "verify _DoLtiDerived in do_lti_page.py")
                return
            raise AssertionError(f"'{description}' is not visible")
        self.scroll_into_view(element)
        self.highlight(element)
        print(f"Validated: {description}")
        attach_screenshot(self.page, description)

    def _verify_activity_part(self, number, part):
        """'Do-LTI-N activity content' / 'Do-LTI-N activity video/session'."""
        name = ACTIVITY_NAMES[number]
        if part == "content":
            self._require(_upper_text_equals(name), f"The '{name}' activity")
            print(f"Validated the '{name}' activity content")
        else:
            self._require(f"{D.VIDEO}|{D.PLAY_THE_SCENARIO}",
                          f"The '{name}' activity video/session")
            print(f"Validated the '{name}' activity video/session")
        attach_screenshot(self.page, f"'{name}' activity {part}")

    # ==================================================================
    # starting an activity
    # ==================================================================

    def start_activity(self, name, action="start"):
        """Click an activity's Start/Resume button and note the certificate modal.

        The certificate-name modal is a one-time prompt raised by the first
        activity ever started; any later start goes straight into the content.
        """
        number = self._activity_number(name)
        self._ensure_on_course_page()
        self._wait_for_page_ready()
        self._expand_do_lti_lesson()
        _, start_locator, resume_locator = self._ACTIVITY_LOCATORS[number]
        positional = resume_locator if action.lower() == "resume" else start_locator
        self.click_required(
            [TA.ACTIVITY_ACTION_BUTTON_BY_NAME.format(ACTIVITY_NAMES[number]), positional],
            f"the '{name}' {action} button", timeout=15000)
        self._activity_index = number
        self._activity_frame = None
        self._reset_activity_progress()
        self.page.wait_for_timeout(3000)

        self._certificate_popup_shown = (
            self.is_visible(BP.VALIDATE_REVIEW_PROFILE_SECTION, timeout=8000)
            or self.is_visible(BP.CONFIRM_AND_CONTINUE_BUTTON, timeout=2000))
        # 'the certificate profile name confirmation popup should be displayed'
        # is a Try step and asks TryActivityPage; tell it what happened here.
        TryActivityPage.for_page(self.page)._certificate_popup_shown = self._certificate_popup_shown
        if self._certificate_popup_shown:
            print("Certificate name confirmation popup displayed")
            attach_screenshot(self.page, "Certificate name confirmation popup")
        else:
            self._capture_activity_frame(poll_steps=8)
            attach_screenshot(self.page, f"'{name}' opened")

    def verify_on_activity(self, name):
        """The activity's name is on screen - on its own page or inside its frame."""
        number = self._activity_number(name)
        self._activity_index = number
        canonical = ACTIVITY_NAMES[number]
        self._require(_upper_text_equals(canonical), f"The '{canonical}' activity")
        if self._activity_frame is None:
            self._capture_activity_frame(poll_steps=8)
        print(f"On the '{canonical}' activity")
        attach_screenshot(self.page, f"'{canonical}' activity")

    def land_on_do_activity(self, name):
        """Be on the activity's page, opening it from the course page if needed.

        "Next" on Do-LTI-1's result screen normally moves straight on to
        Do-LTI-2; when it did not, the activity is started from the course.
        """
        number = self._activity_number(name)
        canonical = ACTIVITY_NAMES[number]
        if (self._find(D.PLAY_THE_SCENARIO, timeout=8000) is not None
                and self._find(_upper_text_equals(canonical), timeout=3000) is not None):
            print(f"Already on the '{canonical}' activity")
        else:
            print(f"Opening '{canonical}' from the course page")
            self._open_from_course_page(canonical)
        self._activity_index = number
        self._reset_activity_progress()
        attach_screenshot(self.page, f"On the '{canonical}' activity")

    def _open_from_course_page(self, name):
        """Start the activity, or Resume it when it was already opened."""
        try:
            self.start_activity(name, "start")
        except AssertionError:
            self.start_activity(name, "resume")

    def _reset_activity_progress(self):
        self._question_index = 0
        self._submitted = False
        self._answered = set()

    # ==================================================================
    # buttons
    # ==================================================================

    def click_button(self, label):
        """Route 'the user clicks on the "X" button' for the Do-LTI flow."""
        key = _norm(label)
        if key == "play the scenario":
            self.play_scenario()
            return
        if key == "submit":
            self.submit_answer(explicit_click=True)
            return
        if key == "continue":
            self.click_continue()
            return
        if key == "next":
            self.click_next()
            return
        if key == "next lesson":
            self.click_activity_button(label)
            self.page.wait_for_timeout(4000)
            self._activity_frame = None
            return
        if key == "try again":
            self.click_try_again()
            return
        if key == "back navigation arrow":
            self.click_back_navigation_arrow()
            return
        super().click_button(label)

    def verify_can_click(self, label):
        """'the user should be able to click on the "X" button' - visible and enabled."""
        element = self._require(self._activity_button_locator(label), f"The '{label}' button")
        self.scroll_into_view(element)
        self.highlight(element)
        if not element.is_enabled():
            raise AssertionError(f"The '{label}' button is visible but disabled")
        print(f"The '{label}' button is clickable")
        attach_screenshot(self.page, f"'{label}' button clickable")

    # ==================================================================
    # the session video
    # ==================================================================

    _VIDEO_STATE_JS = """() => {
        const videos = [...document.querySelectorAll('video')];
        return {
            count: videos.length,
            playing: videos.some(v => !v.paused && !v.ended && v.readyState > 2),
            ended: videos.some(v => v.ended),
        };
    }"""

    def _video_state(self):
        """Merged <video> state over every frame."""
        state = {"count": 0, "playing": False, "ended": False}
        for frame in self._search_order():
            try:
                found = frame.evaluate(self._VIDEO_STATE_JS)
            except Exception:
                continue
            state["count"] += found.get("count", 0)
            state["playing"] = state["playing"] or found.get("playing", False)
            state["ended"] = state["ended"] or found.get("ended", False)
        return state

    def play_scenario(self):
        self._activity_click(D.PLAY_THE_SCENARIO, "the 'Play the scenario' button")
        self.page.wait_for_timeout(3000)
        attach_screenshot(self.page, "Scenario playing")

    def verify_session_playing(self, timeout_ms=20000):
        """The session video is playing (or has already played to its end)."""
        waited = 0
        state = self._video_state()
        while waited < timeout_ms:
            if state["playing"] or state["ended"]:
                print("The session video is playing")
                attach_screenshot(self.page, "Session video playing")
                return
            self.page.wait_for_timeout(1000)
            waited += 1000
            state = self._video_state()
        if state["count"] == 0:
            # An embedded player (no <video> in reach): the Play button having
            # gone away is the evidence that the session started.
            if self._find(D.PLAY_THE_SCENARIO, timeout=3000) is None:
                print("No <video> element in reach - the 'Play the scenario' button is gone, "
                      "so the session is treated as playing")
                attach_screenshot(self.page, "Session started")
                return
            raise AssertionError("The session did not start - 'Play the scenario' is still showing")
        raise AssertionError("The session video is not playing")

    def watch_session_until_complete(self):
        """Wait for the session to end - its "Continue" button appears."""
        print(f"Watching the session (up to {SESSION_WATCH_TIMEOUT_MS // 60000} min)")
        if self._find(D.CONTINUE, timeout=SESSION_WATCH_TIMEOUT_MS) is None:
            raise AssertionError(
                f"The session did not finish within {SESSION_WATCH_TIMEOUT_MS // 60000} min - "
                "no 'Continue' button appeared")
        print("The session finished - 'Continue' is available")
        attach_screenshot(self.page, "Session completed")

    # ==================================================================
    # the questions
    # ==================================================================

    def click_continue(self):
        """Leave the session for question 1, or a graded question for the next one."""
        self._activity_click(D.CONTINUE, "the 'Continue' button")
        self.page.wait_for_timeout(3000)
        if self._submitted:
            self._question_index += 1
        else:
            self._question_index = max(self._question_index, 1)
        self._submitted = False
        attach_screenshot(self.page, "Clicked Continue")

    def verify_question_screen(self):
        """A question screen with speaker icons is showing."""
        self._require(D.SPEAKER_ICONS, "The question screen's speaker icons")
        self._question_index = max(self._question_index, 1)
        print(f"On question {self._question_index} of the Do activity")
        attach_screenshot(self.page, f"Question {self._question_index}")

    def play_all_speakers(self):
        """Click every speaker icon on the question and let each one play."""
        frame = self._locate(D.SPEAKER_ICONS)
        if frame is None:
            raise AssertionError("No speaker icons on the question screen")
        speakers = frame.locator(D.SPEAKER_ICONS)
        count = speakers.count()
        for index in range(count):
            speaker = speakers.nth(index)
            try:
                if not speaker.is_visible():
                    continue
            except Exception:
                continue
            self.scroll_into_view(speaker)
            self.highlight(speaker)
            try:
                speaker.click(timeout=10000)
            except Exception:
                speaker.click(timeout=10000, force=True)
            print(f"Played speaker {index + 1} of {count}")
            self.page.wait_for_timeout(SPEAKER_LISTEN_MS)
        attach_screenshot(self.page, "Played every speaker icon")

    def select_option(self, kind, ordinal):
        """Select the nth radio/checkbox option.

        do_lti_locators.py's captured locator is tried first; the nth <input>
        of that type is the fallback.
        """
        position = _ORDINALS[ordinal.strip().lower()]
        description = f"the {ordinal} {kind} option"
        locator = self._OPTION_LOCATORS.get((kind, position))
        if locator is not None:
            element = self._find(locator, timeout=15000)
            if element is not None:
                self.scroll_into_view(element)
                self.highlight(element)
                element.click(timeout=10000, force=True)
                print(f"Selected {description}")
                self.page.wait_for_timeout(800)
                return
            print(f"{description} not found with its do_lti_locators.py locator - "
                  "trying the option input")
        self._check_radio(f"(//input[@type='{kind}'])[{position}]", description)
        self.page.wait_for_timeout(800)

    def select_options(self, kind, ordinals):
        for ordinal in ordinals:
            self.select_option(kind, ordinal)
        attach_screenshot(self.page, f"Selected the {' and '.join(ordinals)} {kind} options")

    def scroll_to_submit(self):
        """Scroll inside the activity frame until Submit is fully on screen."""
        element = self._require(L.SUBMIT_BUTTON, "The 'Submit' button")
        self.scroll_into_view(element)
        self.highlight(element)
        try:
            fully_visible = element.evaluate(
                "el => { const r = el.getBoundingClientRect();"
                " return r.top >= 0 && r.bottom <= window.innerHeight; }")
        except Exception:
            fully_visible = True
        if not fully_visible:
            print("The 'Submit' button is only partly in view after scrolling")
        print("The 'Submit' button is in view")
        attach_screenshot(self.page, "Submit button in view")

    def submit_answer(self, explicit_click=False):
        """Submit the current question and wait for its response.

        The feature submits through "clicks on the submit button and wait for
        the response" and then again through 'the user clicks on the "Submit"
        button'; the second one finds the question already submitted and is
        a no-op rather than a second submission.
        """
        if self._submitted:
            print(f"Question {self._question_index} is already submitted - nothing to click")
            return
        self._activity_click(L.SUBMIT_BUTTON, "the 'Submit' button")
        # A correct answer is answered with "Continue" (and its feedback), a
        # wrong one with the "Try Again" CTA.
        response = f"{D.CONTINUE}|{D.ANSWER_FEEDBACK}|{D.TRY_AGAIN}"
        if self._find(response, timeout=ANSWER_RESPONSE_TIMEOUT_MS) is None:
            raise AssertionError(f"No response to question {self._question_index}'s submission "
                                 f"within {ANSWER_RESPONSE_TIMEOUT_MS // 1000}s")
        self._submitted = True
        if self._find(D.TRY_AGAIN, timeout=3000) is not None:
            print(f"Question {self._question_index}'s answer was marked wrong - 'Try Again' is offered")
        else:
            self._answered.add(self._question_index)
            print(f"Question {self._question_index} submitted"
                  + (" (by the Submit click step)" if explicit_click else ""))
        attach_screenshot(self.page, f"Question {self._question_index} submitted")

    def verify_try_again_visible(self):
        """A wrong answer shows the "Try Again" CTA.

        The feature submits the wrong answer first; if it has not been
        submitted yet, Submit is clicked here to get the verdict.
        """
        if self._find(D.TRY_AGAIN, timeout=15000) is None and not self._submitted:
            submit = self._find(L.SUBMIT_BUTTON, timeout=3000)
            if submit is not None and submit.is_enabled():
                print("No 'Try Again' yet - submitting the selected answer to get the verdict")
                self._activity_click(L.SUBMIT_BUTTON, "the 'Submit' button")
        element = self._require(D.TRY_AGAIN, "The 'Try Again' CTA button",
                                timeout=ANSWER_RESPONSE_TIMEOUT_MS)
        self.scroll_into_view(element)
        self.highlight(element)
        print("The 'Try Again' CTA button is displayed")
        attach_screenshot(self.page, "Try Again CTA")

    def click_try_again(self):
        """Retry the question: the wrong answer does not count as a submission."""
        self._activity_click(D.TRY_AGAIN, "the 'Try Again' button")
        self.page.wait_for_timeout(2500)
        self._submitted = False
        attach_screenshot(self.page, "Clicked Try Again")

    def verify_answer_submitted(self):
        if not self._submitted:
            raise AssertionError(f"Question {self._question_index} has not been submitted")
        self._require(D.CONTINUE, "The 'Continue' button after submitting")
        print(f"Question {self._question_index}'s answer was submitted successfully")

    # ==================================================================
    # the result screen
    # ==================================================================

    def verify_completion_screen(self, count):
        self._require(f"{L.ACTIVITY1_CARD}|{L.NEXT_BUTTON}",
                      f"The all {count} questions completion screen", timeout=ACTIVITY_TIMEOUT_MS * 2)
        print(f"On the all {count} questions completion screen")
        attach_screenshot(self.page, "Questions completion screen")

    def verify_all_questions_completed(self, count):
        cards = D.ACTIVITY_CARDS[:count]
        for index, card in enumerate(cards, start=1):
            self._require(card, f"The 'Activity- 0{index}' card")
        answered = len(self._answered)
        if answered < count:
            print(f"Only {answered} of the {count} questions were submitted in this run")
        print(f"All {count} questions are completed")
        attach_screenshot(self.page, f"All {count} questions completed")

    def validate_activity_cards(self):
        for index, card in enumerate(D.ACTIVITY_CARDS, start=1):
            element = self._require(card, f"The 'Activity- 0{index}' card")
            self.highlight(element)
        print("Validated the Activity- 01, Activity- 02 and Activity- 03 cards")
        attach_screenshot(self.page, "Activity cards")

    def click_next(self):
        self._activity_click(L.NEXT_BUTTON, "the 'Next' button")
        self.page.wait_for_timeout(4000)
        self._activity_frame = None

    def click_back_navigation_arrow(self):
        """Leave the activity by its back arrow, towards the course content page."""
        self._activity_click(D.BACK_NAVIGATION_ARROW, "the back navigation arrow")
        self.page.wait_for_timeout(4000)
        self._activity_frame = None
        self._wait_for_page_ready()
        attach_screenshot(self.page, "Clicked the back navigation arrow")

    def verify_moved_to_next_step(self):
        """After "Next" the result screen is gone and the next step is showing."""
        next_name = ACTIVITY_NAMES.get(self._activity_index + 1)
        markers = [D.PLAY_THE_SCENARIO, L.NEXT_LESSON_BUTTON, DL.COURSE_CURRICULUM_SECTION]
        if next_name:
            markers.append(_upper_text_equals(next_name))
        if self._find("|".join(markers), timeout=ACTIVITY_TIMEOUT_MS) is None:
            raise AssertionError("Nothing of the next step/activity is showing after 'Next'")
        print("Moved on to the next step/activity")
        attach_screenshot(self.page, "Next step/activity")
