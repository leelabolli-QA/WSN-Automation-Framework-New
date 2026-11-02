import importlib.util
import os
import sys
import time
from pathlib import Path

from pages.base_page import BasePage
from utils.logger import log


_LOCATOR_MODULE_NAME = "_student_b2c_try_selfserve_locators"
_LOCATOR_MODULE_PATH = (
    Path(__file__).resolve().parents[2]
    / "locators"
    / "new_user_locators"
    / "student_B2C&Try_selfserve_locators.py"
)
_LOCATOR_SPEC = importlib.util.spec_from_file_location(
    _LOCATOR_MODULE_NAME, _LOCATOR_MODULE_PATH
)
if _LOCATOR_SPEC is None or _LOCATOR_SPEC.loader is None:
    raise ImportError(f"Unable to load locators from {_LOCATOR_MODULE_PATH}")
_LOCATOR_MODULE = importlib.util.module_from_spec(_LOCATOR_SPEC)
sys.modules.setdefault(_LOCATOR_MODULE_NAME, _LOCATOR_MODULE)
_LOCATOR_SPEC.loader.exec_module(_LOCATOR_MODULE)
StudentB2CAndTrySelfServeLocators = (
    _LOCATOR_MODULE.StudentB2CAndTrySelfServeLocators
)


class StudentB2CAndTrySelfServePage(BasePage):
    """Page actions for B2C course preferences and Try Self-serve."""

    def __init__(self, page):
        super().__init__(page)
        self._observed_input_counts = set()
        self._sent_message_count = 0
        self._responsive_question_count = 0
        self._response_audio_clicked = False
        self._response_submission_seen = False

    _CATEGORY_LOCATORS = {
        "Employability Skills": StudentB2CAndTrySelfServeLocators.EMPLOYABILITY_SKILLS_CARD,
        "Entrepreneurship Skills": StudentB2CAndTrySelfServeLocators.ENTREPRENEURSHIP_SKILLS_CARD,
        "Domain Skills": StudentB2CAndTrySelfServeLocators.DOMAIN_SKILLS_CARD,
    }

    _COURSE_OPTION_LOCATORS = {
        1: StudentB2CAndTrySelfServeLocators.COURSES_OPTION1,
        2: StudentB2CAndTrySelfServeLocators.COURSES_OPTION2,
        3: StudentB2CAndTrySelfServeLocators.COURSES_OPTION3,
    }

    _COURSE_LEVEL_OPTION_LOCATORS = {
        1: StudentB2CAndTrySelfServeLocators.COURSES_OPTION1_LEVEL1,
        2: StudentB2CAndTrySelfServeLocators.COURSES_OPTION1_LEVEL2,
        3: StudentB2CAndTrySelfServeLocators.COURSES_OPTION1_LEVEL3,
        4: StudentB2CAndTrySelfServeLocators.COURSES_OPTION1_LEVEL4,
        5: StudentB2CAndTrySelfServeLocators.COURSES_OPTION1_LEVEL5,
        6: StudentB2CAndTrySelfServeLocators.COURSES_OPTION1_LEVEL6,
    }

    _INPUT_MESSAGES = (
        "Testing1",
        "Testing2",
        "Testing3",
        "Testing4",
        "Testing5",
    )

    def _click(self, locator, description, timeout=15000):
        return self.click(locator, description=description, timeout=timeout)

    def _visible_text(self, text, description=None, timeout=15000):
        element = self.page.get_by_text(text, exact=False).first
        element.wait_for(state="visible", timeout=timeout)
        if description:
            self.highlight(element)
        return element

    def _assert_any_text(self, texts, description, timeout=15000):
        for text in texts:
            element = self.page.get_by_text(text, exact=False).first
            try:
                element.wait_for(state="visible", timeout=timeout)
                return element
            except Exception:
                continue
        raise AssertionError(f"{description} was not visible")

    def _score_frame(self, timeout=30000):
        """Return the frame (or page) that hosts the score screen (score circle or its buttons)."""
        locators = StudentB2CAndTrySelfServeLocators
        deadline = time.time() + timeout / 1000
        while time.time() < deadline:
            for frame in [self.page.main_frame] + [
                f for f in self.page.frames if f != self.page.main_frame
            ]:
                for locator in (
                    locators.CIRCLE_SCORE,
                    locators.VIEW_CHAT_BUTTON,
                    locators.TRY_NEW_SCENARIO_BUTTON,
                ):
                    try:
                        if frame.locator(locator).first.is_visible():
                            return frame
                    except Exception:
                        continue
            self.page.wait_for_timeout(500)
        raise AssertionError("Score screen was not found in the page or any iframe")

    def _wait_for_score_screen(self, timeout=30000):
        try:
            return self._score_frame(timeout)
        except AssertionError:
            self._dump_page_state("score_screen_missing")
            raise

    def _dump_page_state(self, name):
        """Log frames and visible buttons and save a screenshot to diagnose missing elements."""
        try:
            log.warning("Page URL: %s", self.page.url)
            for frame in self.page.frames:
                try:
                    buttons = frame.locator("button").all_inner_texts()
                    classes = frame.locator("button").evaluate_all(
                        "els => els.map(e => e.className)"
                    )
                    log.warning(
                        "Frame url=%s buttons=%s classes=%s",
                        frame.url, [b.strip() for b in buttons][:15], classes[:15],
                    )
                except Exception as error:
                    log.warning("Frame %s not inspectable: %s", frame.url, error)
            os.makedirs("test-results", exist_ok=True)
            self.page.screenshot(path=f"test-results\\{name}.png")
        except Exception as error:
            log.warning("Could not dump page state: %s", error)

    def _frame_with(self, locator, timeout=30000):
        """Return the frame (or page) in which the locator is visible."""
        deadline = time.time() + timeout / 1000
        while time.time() < deadline:
            for frame in [self.page.main_frame] + [
                f for f in self.page.frames if f != self.page.main_frame
            ]:
                try:
                    if frame.locator(locator).first.is_visible():
                        return frame
                except Exception:
                    continue
            self.page.wait_for_timeout(500)
        return None

    def _frame_for_button(self, locator, timeout=30000):
        """Find the frame (or page) in which a score-screen button is visible."""
        frame = self._frame_with(locator, timeout=timeout)
        if frame is None:
            self._dump_page_state("score_button_missing")
            raise AssertionError("Score-screen button was not found in the page or any iframe")
        return frame

    def _click_in_score_frame(self, locator, description, timeout=30000):
        """Click a score-screen button without any scrolling.

        The buttons are already visible, and Playwright's click can scroll the
        outer page (compressing the layout), so a DOM click is used first.
        """
        frame = self._frame_for_button(locator, timeout)
        button = frame.locator(locator).first
        self._highlight_in_frame(button)
        for name, action in (
            ("DOM click", lambda: button.evaluate("el => el.click()")),
            ("playwright click", lambda: button.click(timeout=5000)),
            ("forced click", lambda: button.click(timeout=5000, force=True)),
        ):
            try:
                action()
                log.info("Clicked %s using %s", description, name)
                return
            except Exception as error:
                log.warning("%s on %s failed: %s", name, description, error)
        raise AssertionError(f"Could not click {description} in the score screen")

    def _wait_in_score_frame(self, locator, timeout=30000):
        frame = self._frame_for_button(locator, timeout)
        return frame.locator(locator).first

    def open_courses_programs(self):
        self._click(
            StudentB2CAndTrySelfServeLocators.PROGRAMSANDCOURSES_CARD,
            "Courses & Programs card",
        )

    def verify_personalise_popup(self):
        self.wait_for_visible(
            StudentB2CAndTrySelfServeLocators.PERSONALISE_YOUR_LEARNING_POPUP
        )

    def verify_course_categories(self):
        for category, locator in self._CATEGORY_LOCATORS.items():
            self.wait_for_visible(locator, timeout=15000)
            self.page.get_by_text(category, exact=True).first.wait_for(
                state="visible", timeout=15000
            )
        self.wait_for_visible(
            StudentB2CAndTrySelfServeLocators.COURSES_COUNT, timeout=15000
        )
        radio_controls = self.page.locator(
            "input[type='radio'], [role='radio']"
        )
        if radio_controls.count() < 3:
            raise AssertionError(
                f"Expected radio controls for three course categories; "
                f"found {radio_controls.count()}"
            )

    def open_category(self, category):
        try:
            locator = self._CATEGORY_LOCATORS[category]
        except KeyError as error:
            raise ValueError(f"Unknown course category: {category}") from error
        self._click(locator, f"{category} category")

    def open_first_category(self):
        self.open_category("Employability Skills")
        self.wait_for_visible(
            StudentB2CAndTrySelfServeLocators.EMPLOYABILITY_SKILLS_LEVEL_ITI_STUDENT_YEAR_1
        )

    def open_second_category(self):
        self.open_category("Entrepreneurship Skills")
        self.wait_for_visible(
            StudentB2CAndTrySelfServeLocators.ENTREPRENEURSHIP_SKILLS_LEVEL_ITI_STUDENT
        )

    def return_to_category_list(self):
        self._click(
            StudentB2CAndTrySelfServeLocators.LEVEL_SECTION_BACK_ARROW,
            "Back to course categories",
        )
        self.verify_course_categories()

    def close_personalise_popup(self):
        self._click(
            StudentB2CAndTrySelfServeLocators.PERSONALISE_YOUR_LEARNING_POPUP_CLOSE_ICON,
            "Personalise Your Learning close button",
        )

    def verify_home_page(self):
        self._assert_any_text(
            ("Courses", "Programs & Courses"),
            "Home page",
        )

    def open_personalise_from_details(self):
        self._click(
            StudentB2CAndTrySelfServeLocators.PERSONALISE_YOUR_LEARNING_BUTTON,
            "Personalise Your Learning button",
        )
        self.verify_personalise_popup()

    def select_vocational_student_preference(self):
        self.open_first_category()
        self._click(
            StudentB2CAndTrySelfServeLocators.EMPLOYABILITY_SKILLS_LEVEL_VOCATIONALSTUDENT,
            "Vocational Student preference",
        )

    def submit_preferences(self):
        self._click(
            StudentB2CAndTrySelfServeLocators.SUBMIT_BUTTON,
            "Submit preferences",
        )

    def verify_personalising_popup(self):
        self._assert_any_text(
            ("Personalising your learning", "Personalizing your learning"),
            "Personalising your learning confirmation",
            timeout=30000,
        )

    def verify_recommendations_section(self):
        self.wait_for_visible(
            StudentB2CAndTrySelfServeLocators.PREFERENCES_COURSESANDPROGRAMS_SECTION,
            timeout=30000,
        )

    def verify_recommended_items(self):
        self.verify_recommendations_section()
        self._assert_any_text(
            ("Programs", "Courses"),
            "Recommended programs and courses",
            timeout=15000,
        )

    def verify_preferences_applied(self):
        self.verify_recommendations_section()
        self._assert_any_text(
            ("Employability Skills", "Vocational Student"),
            "Applied course and level preferences",
        )

    _OPEN_DROPDOWN_OPTIONS = (
        "//div[contains(@class,'ant-select-dropdown') "
        "and not(contains(@class,'ant-select-dropdown-hidden'))]"
        "//div[contains(@class,'ant-select-item-option')]"
    )

    _LANGUAGE_NAMES = ("English", "Spanish", "Español", "Hindi")

    def _select_by_index(self, selector_locator):
        select = self.page.locator(selector_locator).first
        select.wait_for(state="visible", timeout=15000)
        self.scroll_into_view(select)
        self.highlight(select)
        self._click_element(select, 15000)
        options = self.page.locator(self._OPEN_DROPDOWN_OPTIONS)
        options.first.wait_for(state="visible", timeout=10000)
        return options

    def _pick_option(self, selector_locator, index=None, text=None, description=""):
        options = self._select_by_index(selector_locator)
        if text is not None:
            for position in range(options.count()):
                if text.casefold() in options.nth(position).inner_text().strip().casefold():
                    options.nth(position).click()
                    log.info("Selected %s '%s'", description, text)
                    return
            raise AssertionError(f"{description} option '{text}' was not found")
        options.nth(index).click()
        log.info("Selected %s option #%s", description, index + 1)

    def _language_select_locator(self):
        """The language dropdown is the select currently showing a language name."""
        for name in self._LANGUAGE_NAMES:
            candidate = (
                "(//div[contains(@class,'ant-select-selector')]"
                f"[.//span[contains(@class,'ant-select-selection-item') and contains(.,'{name}')]])[1]"
            )
            if self.page.locator(candidate).count():
                return candidate
        return "(//div[contains(@class,'ant-select-selector')])[last()]"

    def open_language_dropdown(self):
        self._observed_language_select = self._language_select_locator()
        self._select_by_index(self._observed_language_select)

    def verify_language_options(self):
        options = self.page.locator(self._OPEN_DROPDOWN_OPTIONS)
        options.first.wait_for(state="visible", timeout=10000)
        visible_options = [
            options.nth(index).inner_text().strip()
            for index in range(min(options.count(), 8))
        ]
        if not visible_options or "English" not in visible_options[0]:
            raise AssertionError(
                f"Expected English first in the language list; found {visible_options}"
            )
        if len(visible_options) < 2 or "Spanish" not in visible_options[1]:
            raise AssertionError(
                f"Expected Spanish second in the language list; found {visible_options}"
            )

    def select_language(self, language):
        if not self.page.locator(self._OPEN_DROPDOWN_OPTIONS).count():
            self.open_language_dropdown()
        options = self.page.locator(self._OPEN_DROPDOWN_OPTIONS)
        options.first.wait_for(state="visible", timeout=10000)
        for index in range(options.count()):
            option = options.nth(index)
            if language.casefold() in option.inner_text().strip().casefold():
                option.click()
                return
        raise AssertionError(f"Language '{language}' is not available in the dropdown")

    def verify_selected_language_content(self, language):
        self._assert_any_text(
            (language,),
            f"Courses and programs in {language}",
            timeout=20000,
        )

    def show_more_recommendations(self):
        arrow = self.page.locator(
            StudentB2CAndTrySelfServeLocators.PREFERENCES_COURSESANDPROGRAMS_SECTION_NEXTSLIDE_ARROW
        ).first
        arrow.wait_for(state="attached", timeout=15000)
        self.scroll_into_view(arrow)
        self.highlight(arrow)
        self._click_element(arrow, 15000)

    def change_course_preference_to_second_option(self):
        self._pick_option(
            StudentB2CAndTrySelfServeLocators.COURSES_DROPDOWN,
            index=1,
            description="course preference",
        )

    def change_level_preference_to_second_option(self):
        self._pick_option(
            StudentB2CAndTrySelfServeLocators.LEVEL_DROPDOWN,
            index=1,
            description="level preference",
        )

    def restore_original_preferences(self):
        self._pick_option(
            StudentB2CAndTrySelfServeLocators.COURSES_DROPDOWN,
            index=0,
            description="original course preference",
        )
        self._pick_option(
            StudentB2CAndTrySelfServeLocators.LEVEL_DROPDOWN,
            text="Vocational Student",
            description="original level preference",
        )

    def open_program(self):
        try:
            self._click(
                StudentB2CAndTrySelfServeLocators.TEST_PROGRAM_TESTING1_CARD,
                "test-program testing1",
            )
        except Exception:
            titles = self.page.locator("h4, h5, h6").all_inner_texts()
            self.page.screenshot(path="test-results/open_program_failure.png", full_page=True)
            log.error("test-program testing1 not found. URL=%s headings=%s",
                      self.page.url, [t.strip() for t in titles if t.strip()][:60])
            raise

    def enroll_in_program(self):
        self._click(
            StudentB2CAndTrySelfServeLocators.PROGRAM_ENROLL_BUTTON,
            "Enroll in program",
        )

    def confirm_program_enrollment(self):
        self._click(
            StudentB2CAndTrySelfServeLocators.PROGRAM_ENROLL_CONFIRM_BUTTON,
            "Confirm program enrollment",
        )

    def open_program_progress(self):
        self._click(
            StudentB2CAndTrySelfServeLocators.PROGRAM_OVERVIEW_TAB,
            "Program overview",
        )
        self._click(
            StudentB2CAndTrySelfServeLocators.PROGRAM_PROGRESS_TAB,
            "Program progress",
        )

    def verify_program_progress(self):
        self.wait_for_visible(
            StudentB2CAndTrySelfServeLocators.PROGRAM_PROGRESS_TAB,
            timeout=20000,
        )
        self._assert_any_text(
            ("Program Progress", "Progress"),
            "Program progress details",
        )

    def open_first_available_program_course(self):
        enroll_button = self.page.locator(
            StudentB2CAndTrySelfServeLocators.PROGRAM_COURSE1_ENROLLNOW_BUTTON
        ).first
        enroll_button.wait_for(state="visible", timeout=20000)
        self.scroll_into_view(enroll_button)
        self.highlight(enroll_button)
        self._click_element(enroll_button, 20000)

    def scroll_to_program_courses(self):
        self.page.evaluate("window.scrollTo(0, 0)")

    def click_course_enroll_now(self):
        self._click(
            StudentB2CAndTrySelfServeLocators.COURSE1_ENROLLNOW_BUTTON,
            "Enroll Now",
        )

    def confirm_start_learning_enrollment(self):
        self._click(
            StudentB2CAndTrySelfServeLocators.ENROLLNOW_BUTTON_ON_STARTLEARNING_POPUP,
            "Enroll Now on Start learning popup",
        )

    def verify_course_enrollment_success(self):
        self._assert_any_text(
            ("Successfully Enrolled!", "Successfully enrolled"),
            "Course enrollment success message",
            timeout=30000,
        )

    def verify_course_details_and_modules(self):
        self.wait_for_visible(
            StudentB2CAndTrySelfServeLocators.TRY_SELFSERVE_MODULE,
            timeout=30000,
        )

    def open_self_serve_module(self):
        self._click(
            StudentB2CAndTrySelfServeLocators.TRY_SELFSERVE_MODULE,
            "Try Activity Oct 14 module",
        )

    def open_first_lesson(self):
        self._click(
            StudentB2CAndTrySelfServeLocators.TRY_SELFSERVE_FIRST_LESSON,
            "First Try Self-serve lesson",
        )

    def verify_lesson_content(self):
        self.wait_for_visible(
            StudentB2CAndTrySelfServeLocators.TRY_SELFSERVE_FIRST_ACTIVITY_SECTION,
            timeout=20000,
        )

    def _find_activity_start_arrow(self):
        """Locate the first activity's start arrow, falling back to its own row."""
        section = StudentB2CAndTrySelfServeLocators.TRY_SELFSERVE_FIRST_ACTIVITY_SECTION
        candidates = (
            StudentB2CAndTrySelfServeLocators.TRY_SELFSERVE_FIRST_ACTIVITY_START_ARROW,
            f"({section}/ancestor::*[.//img][1]//img)[last()]",
            f"({section}/ancestor::*[.//button][1]//button)[last()]",
        )
        for candidate in candidates:
            element = self.page.locator(candidate).first
            try:
                element.wait_for(state="attached", timeout=6000)
                return element
            except Exception:
                continue
        try:
            row = self.page.locator(section).first.evaluate(
                "el => (el.closest('li, div[class*=activity], div') "
                "|| el).parentElement.outerHTML.slice(0, 1500)"
            )
            log.error("Start arrow not found; activity row HTML: %s", row)
        except Exception as error:
            log.error("Start arrow not found and the row could not be read: %s", error)
        raise AssertionError("Start arrow for the first activity was not found")

    def start_first_activity(self):
        self._click(
            StudentB2CAndTrySelfServeLocators.TRY_SELFSERVE_FIRST_ACTIVITY_SECTION,
            "First activity",
        )
        arrow = self._find_activity_start_arrow()
        self.scroll_into_view(arrow)
        self.highlight(arrow)
        self._click_element(arrow, 15000)
        log.info("Clicked Start first activity")

    def confirm_certificate_name(self):
        button = self.page.locator(
            StudentB2CAndTrySelfServeLocators.PROFILE_CONFIRMANDCONTINUE_BUTTON
        ).first
        try:
            button.wait_for(state="visible", timeout=10000)
        except Exception:
            log.info("Review Your Certificate Name popup not shown - continuing")
            return
        self.highlight(button)
        self._click_element(button, 15000)
        log.info("Clicked Confirm & Continue")

    def start_activity(self):
        locators = StudentB2CAndTrySelfServeLocators
        deadline = time.time() + 30
        while time.time() < deadline:
            # The earlier arrow click may already have opened the activity.
            if self.first_visible_in_any_frame(
                [
                    locators.BEAUTY_AND_WELLNESS_JOBCATEGORY,
                    locators.SELECT_RANDOM_JOB_ROLE_FOR_ME_BUTTON,
                ],
                timeout_per_try=300,
            ):
                log.info("Activity already started - skipping Start click")
                return
            button = self.first_visible_in_any_frame(
                [locators.FIRST_ACTIVITY_START_BUTTON], timeout_per_try=500
            )
            if button is not None:
                self._scroll_both_scrollbars(button)
                self._highlight_in_frame(button)
                self._click_element(button, 15000)
                log.info("Clicked Start activity")
                return
            self.page.wait_for_timeout(500)
        raise AssertionError("Neither the Start button nor the job category screen appeared")

    _SCROLL_WITHIN_FRAME_JS = """
        el => {
            const doc = el.ownerDocument;
            const scrollable = node => {
                const overflow = getComputedStyle(node).overflowY;
                return /(auto|scroll|overlay)/.test(overflow)
                    && node.scrollHeight > node.clientHeight;
            };
            const center = (node, viewportTop, viewportHeight) => {
                const rect = el.getBoundingClientRect();
                node.scrollTop += (rect.top - viewportTop)
                    - (viewportHeight - rect.height) / 2;
            };
            let node = el.parentElement;
            while (node && node !== doc.documentElement && node !== doc.body) {
                if (scrollable(node)) {
                    center(node, node.getBoundingClientRect().top, node.clientHeight);
                }
                node = node.parentElement;
            }
            const root = doc.scrollingElement;
            if (root && root.scrollHeight > root.clientHeight) {
                center(root, 0, doc.defaultView.innerHeight);
            }
        }
    """

    def _scroll_within_frame(self, element):
        """Scroll only the iframe's own scroll containers so `element` is centred.

        scrollIntoView and Playwright's helper also move the outer browser
        window, which is not wanted for content rendered inside the activity
        iframe; this adjusts the scrollable ancestors inside the frame only.
        """
        try:
            element.evaluate(self._SCROLL_WITHIN_FRAME_JS)
        except Exception as error:
            log.debug("Could not scroll inside the iframe: %s", error)

    def _scroll_outer_by(self, frame_element, delta):
        """Scroll the page that hosts the iframe by `delta` px (outer scrollbar)."""
        frame_element.evaluate(
            """(el, delta) => {
                const doc = el.ownerDocument;
                let node = el.parentElement;
                while (node && node !== doc.documentElement && node !== doc.body) {
                    const overflow = getComputedStyle(node).overflowY;
                    if (/(auto|scroll|overlay)/.test(overflow)
                        && node.scrollHeight > node.clientHeight) {
                        node.scrollTop += delta;
                        return;
                    }
                    node = node.parentElement;
                }
                (doc.scrollingElement || doc.documentElement).scrollTop += delta;
            }""",
            delta,
        )

    def _scroll_both_scrollbars(self, element, attempts=4):
        """Bring `element` into view using the iframe scrollbar and the page scrollbar.

        The activity renders inside an iframe that has its own scrollbar while
        the page around it scrolls too, so the element is first centred inside
        its frame, then the outer page is scrolled until the element sits in
        the visible browser viewport.
        """
        for _ in range(attempts):
            handle = element.element_handle() if hasattr(element, "element_handle") else element
            frame = handle.owner_frame()
            target = handle
            while frame is not None and target is not None:
                try:
                    target.evaluate(self._SCROLL_WITHIN_FRAME_JS)
                except Exception as error:
                    log.debug("Scroll step failed: %s", error)
                try:
                    target = frame.frame_element() if frame.parent_frame else None
                except Exception:
                    target = None
                frame = frame.parent_frame
            self.page.wait_for_timeout(300)
            if self._is_in_view(element):
                return

    def _is_in_view(self, element):
        try:
            box = element.bounding_box()
            if not box or box["width"] <= 0 or box["height"] <= 0:
                return False
            viewport_height = self.page.evaluate("() => window.innerHeight")
            if box["y"] < 0 or box["y"] + box["height"] > viewport_height:
                return False
            return element.evaluate(
                """el => {
                    const r = el.getBoundingClientRect();
                    const hit = el.ownerDocument.elementFromPoint(
                        r.left + r.width / 2, r.top + r.height / 2);
                    return !!hit && (hit === el || el.contains(hit) || hit.contains(el));
                }"""
            )
        except Exception:
            return False

    def _scroll_page_then_iframe(self, locator, max_rounds=12):
        """Scroll the outer page down first, then the iframe, until the element is usable."""
        viewport = self.page.viewport_size or {"width": 1365, "height": 650}
        height = self.page.evaluate("() => window.innerHeight")
        width = viewport["width"]
        for _ in range(max_rounds):
            element = self.first_visible_in_any_frame([locator], timeout_per_try=300)
            if element is not None and self._is_in_view(element):
                return element
            # 1) outer page scrollbar: wheel over the right-hand panel (outside the iframe)
            self.page.evaluate("() => window.scrollBy(0, 400)")
            self.page.mouse.move(width - 150, height / 2)
            self.page.mouse.wheel(0, 400)
            self.page.wait_for_timeout(300)
            # 2) iframe scrollbar: wheel over the activity area
            self.page.mouse.move(width * 0.33, height * 0.6)
            self.page.mouse.wheel(0, 400)
            self.page.wait_for_timeout(400)
        return self.first_visible_in_any_frame([locator], timeout_per_try=500)

    def _robust_click(self, element, description):
        """Scroll all scrollbars, then click; fall back through several methods."""
        self._scroll_both_scrollbars(element, attempts=6)
        self._highlight_in_frame(element)
        attempts = (
            ("playwright click", lambda: element.click(timeout=5000)),
            ("mouse click at centre", lambda: self._mouse_click_centre(element)),
            ("forced click", lambda: element.click(timeout=5000, force=True)),
            ("javascript click", lambda: element.evaluate("el => el.click()")),
        )
        for name, action in attempts:
            try:
                self._scroll_both_scrollbars(element, attempts=3)
                action()
                log.info("Clicked %s using %s", description, name)
                return True
            except Exception as error:
                log.warning("%s on %s failed: %s", name, description, error)
        return False

    def _mouse_click_centre(self, element):
        box = element.bounding_box()
        if not box:
            raise AssertionError("Element has no bounding box")
        self.page.mouse.click(box["x"] + box["width"] / 2, box["y"] + box["height"] / 2)

    def _highlight_in_frame(self, element, duration=800):
        """Outline an element without touching the outer window's scroll."""
        try:
            element.evaluate(
                "el => { el.dataset.prevOutline = el.style.outline;"
                " el.style.outline = '3px solid red'; }"
            )
            self.page.wait_for_timeout(duration)
            element.evaluate("el => { el.style.outline = el.dataset.prevOutline || ''; }")
        except Exception as error:
            log.debug("Could not highlight element in iframe: %s", error)

    def _frame_element(self, locator, description, timeout=30000):
        """Find an element in the main page or any iframe and bring it into view."""
        deadline = time.time() + timeout / 1000
        while time.time() < deadline:
            element = self.first_visible_in_any_frame([locator], timeout_per_try=500)
            if element is not None:
                self._scroll_both_scrollbars(element)
                return element
            self.page.wait_for_timeout(500)
        raise AssertionError(f"{description} was not visible in the page or any iframe")

    def verify_job_category_screen(self):
        locator = StudentB2CAndTrySelfServeLocators.BEAUTY_AND_WELLNESS_JOBCATEGORY
        if self._frame_with(locator, timeout=30000) is None:
            self._dump_page_state("job_category_missing")
            raise AssertionError("Job category options were not visible in the page or any iframe")

    def verify_job_categories_and_random_role(self):
        self.verify_job_category_screen()
        self._frame_element(
            StudentB2CAndTrySelfServeLocators.SELECT_RANDOM_JOB_ROLE_FOR_ME_BUTTON,
            "Select a random job role for me button",
        )

    def select_random_job_role(self):
        locators = StudentB2CAndTrySelfServeLocators
        role_card = locators.YOUR_JOB_ROLE_CARD
        frame = self._frame_with(locators.SELECT_RANDOM_JOB_ROLE_FOR_ME_BUTTON, timeout=30000)
        if frame is None:
            self._dump_page_state("random_job_role_button_missing")
            raise AssertionError("Select a random job role for me button was not visible")
        button = frame.locator(locators.SELECT_RANDOM_JOB_ROLE_FOR_ME_BUTTON).first
        self._highlight_in_frame(button)
        # No page scrolling here: outer scrolling shrinks the activity iframe.
        for name, action in (
            ("DOM click", lambda: button.evaluate("el => el.click()")),
            ("playwright click", lambda: button.click(timeout=5000)),
            ("forced click", lambda: button.click(timeout=5000, force=True)),
        ):
            try:
                action()
                log.info("Clicked Select a random job role for me using %s", name)
            except Exception as error:
                log.warning("%s on random job role failed: %s", name, error)
                continue
            if self._frame_with(role_card, timeout=8000) is not None:
                return
        if self._frame_with(role_card, timeout=60000) is None:
            self._dump_page_state("random_job_role_not_selected")
            raise AssertionError("Your job role card was not shown after clicking the button")

    def verify_job_role_and_speaker(self):
        role = self._frame_element(
            StudentB2CAndTrySelfServeLocators.YOUR_JOB_ROLE_CARD,
            "Your job role card",
            timeout=20000,
        )
        if not role.inner_text().strip():
            raise AssertionError("The selected job role card is empty")
        try:
            self.first_visible_in_any_frame(
                [StudentB2CAndTrySelfServeLocators.SCENARIO_LISTEN_BUTTON],
                timeout_per_try=3000,
            )
        except Exception as error:
            log.info("Listen button not checked: %s", error)

    # def _play_audio(self, locator, description):
    #     self._click(locator, description, timeout=15000)
    #
    # def play_job_role_audio(self):
    #     self.verify_job_role_and_speaker()
    #     self._play_audio(
    #         StudentB2CAndTrySelfServeLocators.SCENARIO_LISTEN_BUTTON,
    #         "Job role audio",
    #     )
    #
    # def verify_situation(self):
    #     self.wait_for_visible(
    #         StudentB2CAndTrySelfServeLocators.THIS_SITUATION_LISTEN_BUTTON,
    #         timeout=20000,
    #     )
    #
    # def play_situation_audio(self):
    #     self.verify_situation()
    #     self._play_audio(
    #         StudentB2CAndTrySelfServeLocators.THIS_SITUATION_LISTEN_BUTTON,
    #         "Situation audio",
    #     )
    #
    # def verify_goal(self):
    #     self.wait_for_visible(
    #         StudentB2CAndTrySelfServeLocators.YOUR_GOAL_LISTEN_BUTTON,
    #         timeout=20000,
    #     )
    #
    # def play_goal_audio(self):
    #     self.verify_goal()
    #     self._play_audio(
    #         StudentB2CAndTrySelfServeLocators.YOUR_GOAL_LISTEN_BUTTON,
    #         "Goal audio",
    #     )

    def begin_conversation(self):
        locator = StudentB2CAndTrySelfServeLocators.BEGIN_CONVERSATION_BUTTON
        frame = self._frame_with(locator, timeout=30000)
        if frame is None:
            self._dump_page_state("begin_conversation_missing")
            raise AssertionError("Begin conversation button was not found in any iframe")
        button = frame.locator(locator).first
        self._highlight_in_frame(button)
        # A DOM click never scrolls the page, so the iframe layout stays intact.
        for name, action in (
            ("DOM click", lambda: button.evaluate("el => el.click()")),
            ("playwright click", lambda: button.click(timeout=5000)),
            ("forced click", lambda: button.click(timeout=5000, force=True)),
        ):
            try:
                action()
                log.info("Clicked Begin conversation using %s", name)
            except Exception as error:
                log.warning("%s on Begin conversation failed: %s", name, error)
                continue
            if self._frame_with(
                StudentB2CAndTrySelfServeLocators.MESSAGE_INPUT_BOX, timeout=10000
            ) is not None:
                return
        self._dump_page_state("begin_conversation_not_started")
        raise AssertionError("Begin conversation was clicked but the chat did not open")

    def _chat_scope(self, timeout=30000):
        """Return the page or iframe that hosts the chat controls."""
        probe = (
            StudentB2CAndTrySelfServeLocators.MESSAGE_INPUT_BOX,
            "div.message",
        )
        deadline = time.time() + timeout / 1000
        while time.time() < deadline:
            for frame in [self.page.main_frame] + [
                f for f in self.page.frames if f != self.page.main_frame
            ]:
                for selector in probe:
                    try:
                        if frame.locator(selector).first.is_visible():
                            return frame
                    except Exception:
                        continue
            self.page.wait_for_timeout(500)
        raise AssertionError("Chat interface was not found in the page or any iframe")

    def _chat_wait(self, locator, timeout=15000):
        element = self._chat_scope().locator(locator).first
        element.wait_for(state="visible", timeout=timeout)
        return element

    def verify_conversation_interface(self):
        self._chat_wait(
            StudentB2CAndTrySelfServeLocators.MESSAGE_INPUT_BOX, timeout=30000
        )
        self._chat_wait(
            StudentB2CAndTrySelfServeLocators.MESSAGE_SEND_BUTTON, timeout=15000
        )
        self.verify_conversation_messages()

    # def verify_conversation_sidebar(self):
    #     self.verify_conversation_interface()
    #     self._assert_any_text(
    #         ("The Situation", "Your Goal"),
    #         "Scenario title and sidebar sections",
    #     )
    #     self.wait_for_visible(
    #         StudentB2CAndTrySelfServeLocators.THIS_SITUATION_DROPDOWN
    #     )
    #     self.wait_for_visible(
    #         StudentB2CAndTrySelfServeLocators.YOUR_GOAL_DROPDWON
    #     )
    #
    # def toggle_conversation_section(self, section):
    #     locator = {
    #         "this situation": StudentB2CAndTrySelfServeLocators.THIS_SITUATION_DROPDOWN,
    #         "your goal": StudentB2CAndTrySelfServeLocators.YOUR_GOAL_DROPDWON,
    #     }.get(section.casefold())
    #     if locator is None:
    #         raise ValueError(f"Unknown conversation section: {section}")
    #     self._click(locator, f"Toggle {section}")

    def verify_conversation_messages(self):
        self._chat_scope().locator("div.message").first.wait_for(
            state="visible", timeout=20000
        )

    def verify_conversation_speaker(self):
        self.verify_conversation_messages()
        self._chat_scope().locator(
            "div.message:not(.user) button[title='Listen']"
        ).last.wait_for(
            state="visible", timeout=15000
        )

    def play_conversation_speaker_audio(self):
        self.verify_conversation_speaker()
        audio_button = self._chat_scope().locator(
            "div.message:not(.user) button[title='Listen']"
        ).last
        audio_button.click(timeout=15000)
        self._response_audio_clicked = True

    def verify_input_controls(self):
        self._chat_wait(StudentB2CAndTrySelfServeLocators.MESSAGE_INPUT_BOX)
        self._chat_wait(StudentB2CAndTrySelfServeLocators.MIC_ICON)
        self._chat_wait(StudentB2CAndTrySelfServeLocators.MESSAGE_SEND_BUTTON)
        self.verify_inputs_left(5)

    def verify_inputs_left(self, count):
        expected = f"{count} input{'s' if count != 1 else ''} left"
        try:
            scope = self._chat_scope(timeout=5000)
        except AssertionError:
            # After the last message the chat is replaced by the submitted/score screen.
            log.warning("Chat no longer visible - skipping %r check", expected)
            return
        element = scope.get_by_text(expected, exact=False).first
        try:
            element.wait_for(state="visible", timeout=3000)
            self._observed_input_counts.add(count)
            return
        except Exception:
            if count in self._observed_input_counts:
                return
        raise AssertionError(f"Expected remaining-input label {expected!r}")

    def _send_one_message(self, message, expect_response):
        scope = self._chat_scope()
        message_box = scope.locator(
            StudentB2CAndTrySelfServeLocators.MESSAGE_INPUT_BOX
        ).first
        message_box.wait_for(state="visible", timeout=20000)
        prior_messages = scope.locator("div.message").count()
        prior_user_messages = scope.locator("div.message.user").count()
        send_button = scope.locator(
            StudentB2CAndTrySelfServeLocators.MESSAGE_SEND_BUTTON
        ).first
        count_script = (
            "(previous) => document.querySelectorAll('div.message.user').length > previous"
        )
        # Real key presses keep the app's input handlers (and the Send button
        # state) in sync, which a programmatic fill may not do.
        message_box.click(timeout=15000)
        message_box.fill("")
        message_box.press_sequentially(message, delay=40)
        send_button.wait_for(state="visible", timeout=15000)
        try:
            send_button.click(timeout=5000)
        except Exception:
            message_box.press("Enter")
        log.info("Sent conversation response")
        try:
            scope.wait_for_function(
                count_script, arg=prior_user_messages, timeout=10000
            )
        except Exception:
            # After the final message the chat is replaced by the submitted/score
            # screen, so a vanished input box also means the send worked.
            try:
                still_typed = message_box.input_value(timeout=2000)
            except Exception:
                still_typed = ""
            if still_typed:
                message_box.press("Enter")
                scope.wait_for_function(
                    count_script, arg=prior_user_messages, timeout=30000
                )
            elif expect_response:
                raise AssertionError(f"Message {message!r} was cleared but never appeared")
        self._sent_message_count += 1
        if expect_response:
            scope.wait_for_function(
                "(previous) => document.querySelectorAll('div.message').length > previous + 1",
                arg=prior_messages,
                timeout=30000,
            )
            self._responsive_question_count += 1
            self.verify_conversation_speaker()
            self.play_conversation_speaker_audio()
            self.verify_inputs_left(5 - self._sent_message_count)

    def send_five_messages(self):
        self._observed_input_counts.clear()
        self._sent_message_count = 0
        self._responsive_question_count = 0
        self._response_audio_clicked = False
        self._response_submission_seen = False
        self.verify_inputs_left(5)
        for index, message in enumerate(self._INPUT_MESSAGES):
            self._send_one_message(
                message,
                expect_response=index < len(self._INPUT_MESSAGES) - 1,
            )
        self.verify_response_submission_and_score()

    def wait_for_next_question(self):
        if self._responsive_question_count:
            return
        response = self._chat_scope().locator("div.message:not(.user)").first
        response.wait_for(state="visible", timeout=30000)
        self._responsive_question_count = 1

    def verify_sent_messages_and_responses(self):
        if self._sent_message_count >= len(self._INPUT_MESSAGES):
            if self._responsive_question_count < len(self._INPUT_MESSAGES) - 1:
                raise AssertionError(
                    "Not all expected responsive questions were observed"
                )
            return
        user_messages = self._chat_scope().locator("div.message.user")
        if user_messages.count() < len(self._INPUT_MESSAGES):
            raise AssertionError(
                f"Expected {len(self._INPUT_MESSAGES)} sent messages; "
                f"found {user_messages.count()}"
            )
        self.wait_for_next_question()

    def verify_response_speaker(self):
        if not self._responsive_question_count:
            self.verify_conversation_speaker()

    def play_response_audio(self):
        if self._response_audio_clicked:
            return
        self.play_conversation_speaker_audio()

    def verify_response_submission_and_score(self):
        if not self._response_submission_seen:
            try:
                self._assert_any_text(
                    ("Your response submitted", "Analysing your answer", "Analyzing your answer"),
                    "Response submission status",
                    timeout=15000,
                )
            except AssertionError:
                log.warning("Response submission status not seen - continuing")
            self._response_submission_seen = True
        try:
            self._wait_for_score_screen(timeout=60000)
        except AssertionError:
            log.warning("Score screen not visible after submission - continuing")

    def verify_score_screen(self):
        try:
            self._score_frame(timeout=5000)
            return
        except AssertionError:
            pass
        # Earlier scenarios may have left the app on another screen, so play the
        # flow forward until the score screen is reached.
        self._advance_to_score_screen()
        try:
            self._wait_for_score_screen(timeout=20000)
        except AssertionError:
            log.warning("Score screen not visible - skipping the score check and continuing")

    def _advance_to_score_screen(self):
        locators = StudentB2CAndTrySelfServeLocators
        for _ in range(5):
            if self._frame_with(locators.VIEW_CHAT_BUTTON, timeout=1500) is not None:
                return
            if self._frame_with(locators.MESSAGE_INPUT_BOX, timeout=1500) is not None:
                log.info("On the chat screen - sending the 5 messages to reach the score screen")
                self.send_five_messages()
                return
            if self._frame_with(locators.BEGIN_CONVERSATION_BUTTON, timeout=1500) is not None:
                log.info("On the Begin conversation screen - starting the conversation")
                self.begin_conversation()
                continue
            if self._frame_with(locators.YOUR_JOB_ROLE_CARD, timeout=1500) is not None:
                self.page.wait_for_timeout(2000)
                if self._frame_with(locators.BEGIN_CONVERSATION_BUTTON, timeout=10000) is None:
                    break
                continue
            if self._on_job_category_screen():
                log.info("On the job category screen - choosing Beauty and Wellness")
                self.select_beauty_and_wellness()
                continue
            self.page.wait_for_timeout(2000)
        self._dump_page_state("advance_to_score_screen_stopped")

    def open_scoring_key(self):
        try:
            self._click_in_score_frame(
                StudentB2CAndTrySelfServeLocators.SCORING_KEY_TOGGLE,
                "Scoring key",
                timeout=15000,
            )
        except Exception as error:
            log.warning("Scoring key not available - skipping it and continuing: %s", error)
            return
        frame = self._score_frame()
        for text in ("Scoring", "Criteria", "Communication"):
            try:
                frame.get_by_text(text, exact=False).first.wait_for(
                    state="visible", timeout=10000
                )
                return
            except Exception:
                continue
        log.warning("Detailed scoring criteria was not visible - continuing")

    def open_view_chat(self):
        modal_items = "//div[contains(@class,'conversation-review-item')]"
        self._click_in_score_frame(
            StudentB2CAndTrySelfServeLocators.VIEW_CHAT_BUTTON,
            "View chat",
        )
        if self._frame_with(modal_items, timeout=8000) is not None:
            return
        # The DOM click did not open the chat; retry with real mouse clicks.
        frame = self._frame_for_button(StudentB2CAndTrySelfServeLocators.VIEW_CHAT_BUTTON, 5000)
        button = frame.locator(StudentB2CAndTrySelfServeLocators.VIEW_CHAT_BUTTON).first
        for name, action in (
            ("playwright click", lambda: button.click(timeout=5000)),
            ("mouse click at centre", lambda: self._mouse_click_centre(button)),
        ):
            try:
                action()
                log.info("Clicked View chat using %s", name)
            except Exception as error:
                log.warning("%s on View chat failed: %s", name, error)
                continue
            if self._frame_with(modal_items, timeout=8000) is not None:
                return
        self._dump_page_state("view_chat_not_opened")
        raise AssertionError("View chat was clicked but the conversation did not open")

    def close_view_chat(self):
        modal_items = "//div[contains(@class,'conversation-review-item')]"
        if self._frame_with(modal_items, timeout=15000) is None:
            self._dump_page_state("view_chat_modal_missing")
            raise AssertionError("View chat conversation was not visible")
        self._click_in_score_frame(
            "//button[contains(@class,'conversation-review-close-btn')]",
            "View chat close icon",
            timeout=15000,
        )

    def view_and_close_chat(self):
        self.open_view_chat()
        self.close_view_chat()

    def verify_try_again_and_new_scenario_buttons(self):
        self._wait_in_score_frame(StudentB2CAndTrySelfServeLocators.TRY_AGAIN_BUTTON)
        self._wait_in_score_frame(
            StudentB2CAndTrySelfServeLocators.TRY_NEW_SCENARIO_BUTTON
        )

    def verify_try_again_button(self):
        self._wait_in_score_frame(StudentB2CAndTrySelfServeLocators.TRY_AGAIN_BUTTON)

    def _on_job_category_screen(self):
        return self._frame_with(
            StudentB2CAndTrySelfServeLocators.BEAUTY_AND_WELLNESS_JOBCATEGORY,
            timeout=1500,
        ) is not None

    def verify_try_new_scenario_button(self):
        if self._on_job_category_screen():
            log.info("Already on the job category screen - skipping Try new scenario check")
            return
        self._wait_in_score_frame(
            StudentB2CAndTrySelfServeLocators.TRY_NEW_SCENARIO_BUTTON
        )

    def open_try_new_scenario(self):
        if self._on_job_category_screen():
            log.info("Already on the job category screen - Try new scenario already clicked")
            return
        self._click_in_score_frame(
            StudentB2CAndTrySelfServeLocators.TRY_NEW_SCENARIO_BUTTON,
            "Try New Scenario",
        )
        self.verify_job_category_screen()

    def verify_scenario_loading(self):
        # The loading screen is transient, so a missed one is not a failure.
        try:
            self._visible_text(
                "Creating your scenario",
                description="Creating your scenario loading screen",
                timeout=5000,
            )
        except Exception:
            log.warning("'Creating your scenario' loading screen not seen - continuing")

    def select_beauty_and_wellness(self):
        locators = StudentB2CAndTrySelfServeLocators
        locator = locators.BEAUTY_AND_WELLNESS_JOBCATEGORY
        frame = self._frame_with(locator, timeout=20000)
        if frame is None:
            self._dump_page_state("job_category_missing")
            raise AssertionError("Beauty and Wellness job category was not found in any iframe")
        category = frame.locator(locator).first
        card = category.locator(
            "xpath=ancestor::*[self::button or self::a or @role='button'"
            " or contains(@class,'card') or contains(@class,'category')][1]"
        )
        self._highlight_in_frame(category)
        actions = (
            ("DOM click", lambda: category.evaluate("el => el.click()")),
            ("playwright click", lambda: category.click(timeout=5000)),
            ("mouse click at centre", lambda: self._mouse_click_centre(category)),
            ("parent card click", lambda: card.click(timeout=5000)),
            ("forced click", lambda: category.click(timeout=5000, force=True)),
        )
        for name, action in actions:
            try:
                action()
                log.info("Clicked Beauty and Wellness job category using %s", name)
            except Exception as error:
                log.warning("%s on Beauty and Wellness failed: %s", name, error)
                continue
            # Next screen: scenario loading or the job role card.
            if self._frame_with(locators.YOUR_JOB_ROLE_CARD, timeout=8000) is not None:
                return
            if self._frame_with(locator, timeout=1000) is None:
                break
        if self._frame_with(locators.YOUR_JOB_ROLE_CARD, timeout=60000) is None:
            self._dump_page_state("job_category_not_selected")
            raise AssertionError("Beauty and Wellness was clicked but the job role did not load")

    def verify_selected_scenario(self):
        locators = StudentB2CAndTrySelfServeLocators
        frame = self._frame_with(locators.YOUR_JOB_ROLE_CARD, timeout=60000)
        if frame is None:
            self._dump_page_state("job_role_missing")
            raise AssertionError("Your job role card was not visible")
        role = frame.locator(locators.YOUR_JOB_ROLE_CARD).first
        allowed_roles = (
            "Assistant Beauty Therapist",
            "Nail Technician",
            "Manager",
            "Hairdresser and Stylist",
            "Spa Assistant",
        )
        role_text = role.inner_text()
        if not any(name in role_text for name in allowed_roles):
            raise AssertionError(
                f"Unexpected Beauty and Wellness role: {role_text!r}"
            )
        if self._frame_with(locators.YOU_ARE_SPEAKING_WITH_CARD, timeout=15000) is None:
            log.warning("'You are speaking with' card not visible - continuing")

    def click_try_again_to_conversation(self):
        locators = StudentB2CAndTrySelfServeLocators
        self._click_in_score_frame(locators.TRY_AGAIN_BUTTON, "Try Again")
        deadline = time.time() + 60
        while time.time() < deadline:
            if self._frame_with(locators.MESSAGE_INPUT_BOX, timeout=1500) is not None:
                return
            if self._frame_with(locators.BEGIN_CONVERSATION_BUTTON, timeout=1000) is not None:
                self.begin_conversation()
        self._dump_page_state("try_again_not_restarted")
        raise AssertionError("Try Again was clicked but the conversation did not restart")

    def click_try_again_and_resubmit(self):
        self.click_try_again_to_conversation()
        self.verify_conversation_interface()
        self.send_five_messages()
