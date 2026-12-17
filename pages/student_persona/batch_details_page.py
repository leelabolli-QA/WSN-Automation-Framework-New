"""Student persona - Batch Details screen (features/student.feature >
"Batch Details validation").

Flow: Programs & Courses > In Progress > batch-mode course > View Batch >
batch details (timeline, General Info, Batch Activity chats, Regional Manager
and Faculty chats, Upcoming Activities, Batch Members > student profile chat).

Every element is looked up from a list: the locator in Batchdetails_locators.py
first, then text-based fallbacks derived from the screen. The class-based
locators (e.g. COURSE_TIMELINE_SECTION's exact "timeline " class) break on
small markup changes, which is what stopped the run at the timeline step.
Locators not yet in the locator file (Batch Members flow) are read with
getattr, so adding them there makes them take priority automatically.
"""

import time

from locators.student_persona_locators.Batchdetails_locators import (
    BatchDetailsLocators as L,
)
from locators.student_persona_locators.programs_and_courses_locators import (
    ProgramsAndCoursesLocators as PL,
)
from pages.base_page import LONG_TIMEOUT
from pages.student_persona.student_persona_page import CARD_TIMEOUT, StudentPersonaPage
from utils.logger import log

CHAT_TIMEOUT = 30000


def _loc(name):
    """A locator from BatchDetailsLocators, or None when it is not defined yet."""
    return getattr(L, name, None)


def _text(tag_text, exact=True):
    test = f"normalize-space(.)='{tag_text}'" if exact else f"contains(normalize-space(.),'{tag_text}')"
    return (f"(//*[self::p or self::span or self::div or self::button or self::a "
            f"or self::h1 or self::h2 or self::h3 or self::h4 or self::h5 or self::h6]"
            f"[{test}][not(*[{test}])])[1]")


def _row_icon(label, exact=True):
    """The chat icon on the same row as `label` (last image/svg in that row)."""
    test = f"normalize-space(text())='{label}'" if exact else f"contains(normalize-space(text()),'{label}')"
    return (f"(//*[{test}]/ancestor::*[count(.//img | .//*[name()='svg']) >= 2][1]"
            f"//*[self::img or name()='svg'])[last()]")


def _after_icon(heading):
    """The first chat image that follows a section heading."""
    return (f"(//*[normalize-space(text())='{heading}']"
            f"/following::img[contains(translate(@alt,'CHAT','chat'),'chat')])[1]")


T = {
    "timeline": [
        _loc("COURSE_TIMELINE_SECTION"),
        "(//div[contains(concat(' ', normalize-space(@class), ' '), ' timeline ')])[1]",
        "(//*[normalize-space(text())='Course Timeline']/ancestor::div[1])[1]",
    ],
    "general_info_tab": [_loc("GENERAL_INFO_TAB"), _text("General Info")],
    "assessment_schedule": [_loc("ASSESSMENT_SCHEDULE_SECTION"),
                            _text("Assessment Schedule", exact=False)],
    "batch_activity": [_loc("BATCH_ACTIVITY_SECTION"), _text("Batch Activity")],
    "announcements_icon": [_loc("ANNOUNCEMENTS_CHAT_ICON"), _row_icon("Announcements")],
    "community_icon": [_loc("COMMUNITY_CHAT_ICON"), _row_icon("Community", exact=False)],
    "chat_input": [_loc("CHAT_INPUT_FIELD"), "(//textarea)[last()]",
                   "(//*[@contenteditable='true'])[last()]"],
    "chat_send": [_loc("CHAT_SEND_ICON"), "(//img[contains(translate(@alt,'SEND','send'),'send')])[last()]",
                  "(//button[contains(translate(@aria-label,'SEND','send'),'send') or normalize-space()='Send'])[last()]"],
    "faculty_section": [_loc("BATCH_FACULTY_SECTION"), _text("Batch Faculty")],
    "faculty_icon": [_loc("FIRST_FACULTY_CHAT_ICON"), _after_icon("Batch Faculty")],
    "rm_section": [_loc("BATCH_REGIONAL_MANAGER_SECTION"), _text("Batch Regional Manager")],
    "rm_icon": [_loc("FIRST_REGIONAL_MANAGER_CHAT_ICON"), _after_icon("Batch Regional Manager")],
    "upcoming": [_loc("UPCOMING_ACTIVITIES_SECTION"), _text("Upcoming Activities", exact=False)],
    # Batch Members flow - add these names to Batchdetails_locators.py to override.
    "batch_members_tab": [_loc("BATCH_MEMBERS_TAB"), _text("Batch Members")],
    "first_student_card": [
        _loc("FIRST_STUDENT_CARD"),
        "(//*[normalize-space(text())='Student']/ancestor::*[.//img][1])[1]",
        "(//section[@data-testid='cohort-detail.cohort-member.list']//*[contains(@class,'card')])[1]",
    ],
    "profile_information": [_loc("PROFILE_INFORMATION_SECTION"),
                            _text("Profile Information", exact=False)],
    "profile_chat_icon": [
        _loc("PROFILE_CHAT_ICON"),
        "(//*[contains(normalize-space(text()),'Profile Information')]"
        "/following::img[contains(translate(@alt,'CHAT','chat'),'chat')])[1]",
        "(//img[contains(translate(@alt,'CHAT','chat'),'chat')])[1]",
    ],
}


class StudentBatchDetailsPage(StudentPersonaPage):
    """Actions and validations for the student Batch Details screen."""

    # ---------- locator helpers ----------
    def _find(self, key, timeout=CARD_TIMEOUT):
        """Poll every candidate for `key` together; return the first visible one."""
        candidates = [c for c in T[key] if c]
        deadline = time.monotonic() + timeout / 1000
        while True:
            for candidate in candidates:
                element = self.page.locator(candidate).first
                try:
                    if element.is_visible():
                        return element
                except Exception:
                    continue
            if time.monotonic() >= deadline:
                return None
            self.page.wait_for_timeout(300)

    def _require(self, key, description, timeout=CARD_TIMEOUT):
        element = self._find(key, timeout)
        if element is None:
            # Not visible yet - it may sit below the fold of a lazy-rendered page.
            self.scroll_to_bottom()
            element = self._find(key, timeout=5000)
        assert element is not None, f"{description} is not visible"
        self.scroll_into_view(element)
        self.show_element(element)
        log.info("Validated %s", description)
        return element

    def _click(self, key, description, timeout=CARD_TIMEOUT):
        element = self._require(key, description, timeout)
        element.click(timeout=timeout)
        log.info("Clicked %s", description)

    # ---------- navigation ----------
    def ensure_programs_and_courses(self):
        if self.is_visible(PL.IN_PROGRESS_TAB, timeout=3000):
            return
        self.open_card_from_dashboard(
            PL.PROGRAMS_AND_COURSES_CARD,
            "Programs & Courses card",
            ready_locator=PL.IN_PROGRESS_TAB,
        )

    @staticmethod
    def _course_card_locator(course):
        if course.strip().lower() == "jobready - employability skills":
            return L.BATCH_MODE_COURSE
        return f"(//h4[normalize-space()='{course}'])[1]"

    def open_course(self, course):
        locator = self._course_card_locator(course)
        self.scroll_into_view(locator)
        self.click(locator, f"'{course}' course card", timeout=CARD_TIMEOUT)
        self.wait_for_visible(L.VIEW_BATCH_BUTTON, timeout=LONG_TIMEOUT)
        log.info("Opened the course details of '%s'", course)

    def open_view_batch(self):
        self.click(L.VIEW_BATCH_BUTTON, "View Batch button", timeout=CARD_TIMEOUT)
        self.wait_for_visible(L.BATCH_NAME, timeout=LONG_TIMEOUT)
        log.info("Landed on the batch details screen")

    def _on_batch_details(self, timeout=3000):
        return self.is_visible(L.BATCH_NAME, timeout=timeout)

    def back_to_batch_details(self):
        """Browser back from a chat/profile screen; a second back if needed."""
        for _ in range(2):
            self.go_back()
            self.wait_for_load("domcontentloaded", timeout=LONG_TIMEOUT)
            if self._on_batch_details(timeout=CARD_TIMEOUT // 2):
                log.info("Back on the batch details screen")
                return
        self.validate_visible(L.BATCH_NAME, "Batch name on the batch details screen",
                              timeout=CARD_TIMEOUT)

    def _ensure_batch_details(self):
        """Sections below are only on batch details - leave an open chat first."""
        if not self._on_batch_details():
            self.back_to_batch_details()

    def _scroll_to_top(self):
        self.page.evaluate("() => window.scrollTo(0, 0)")
        self.pause(300)

    # ---------- batch header / timeline / general info ----------
    def validate_batch_and_course_name(self):
        batch = self.validate_visible(L.BATCH_NAME, "Batch name", timeout=CARD_TIMEOUT)
        course = self.validate_visible(L.COURSE_NAME, "Course name", timeout=CARD_TIMEOUT)
        assert batch.inner_text().strip(), "Batch name is empty"
        assert course.inner_text().strip(), "Course name is empty"
        log.info("Batch '%s' / course '%s'", batch.inner_text().strip(),
                 course.inner_text().strip())

    def validate_course_timeline(self):
        timeline = self._require("timeline", "Course timeline section")
        text = " ".join(timeline.inner_text().split())
        assert "Start Date" in text and "End Date" in text, \
            f"Course timeline has no start/end dates (text: {text!r})"

    def validate_general_info(self):
        self._click("general_info_tab", "General Info tab")
        # The General Info tab opens on Batch Activity; Assessment Schedule is
        # only listed when the batch has scheduled assessments.
        self._require("batch_activity", "Batch Activity section")
        if self._find("assessment_schedule", timeout=3000) is not None:
            log.info("Assessment Schedule section is shown")
        else:
            log.info("No Assessment Schedule section for this batch")

    # ---------- chats ----------
    def _wait_for_chat_screen(self):
        self.wait_for_load("domcontentloaded", timeout=LONG_TIMEOUT)
        self.pause(1500)  # the chat renders its message list after navigation

    def _open_chat(self, section_key, section_name, icon_key, icon_name):
        self._ensure_batch_details()
        self._require(section_key, section_name)
        self._click(icon_key, icon_name)
        self._wait_for_chat_screen()

    def open_announcements_chat_and_validate_read_only(self):
        self._open_chat("batch_activity", "Batch Activity section",
                        "announcements_icon", "Announcements chat icon")
        assert not self.is_visible("//textarea", timeout=3000), \
            "Announcements chat should be read-only, but a chat input field is shown"
        log.info("Validated the Announcements chat has no input field")

    def _wait_for_chat_input(self):
        assert self._find("chat_input", timeout=CHAT_TIMEOUT) is not None, \
            "The chat screen did not load (no chat input field)"

    def open_community_chat(self):
        self._open_chat("batch_activity", "Batch Activity section",
                        "community_icon", "Community chat icon")
        self._wait_for_chat_input()

    def open_first_regional_manager_chat(self):
        self._open_chat("rm_section", "Batch Regional Manager section",
                        "rm_icon", "first Regional Manager chat icon")
        self._wait_for_chat_input()

    def open_first_faculty_chat(self):
        self._open_chat("faculty_section", "Batch Faculty section",
                        "faculty_icon", "first Faculty chat icon")
        self._wait_for_chat_input()

    def send_chat_message(self, message):
        field = self._require("chat_input", "chat input field", timeout=CHAT_TIMEOUT)
        field.click()
        field.fill(message)
        log.info("Entered '%s' in the chat input field", message)
        send = self._find("chat_send", timeout=5000)
        if send is not None:
            send.click()
            log.info("Clicked the chat send icon")
        else:
            field.press("Enter")
            log.info("No send icon found - pressed Enter to send")
        self.page.get_by_text(message, exact=True).last.wait_for(
            state="visible", timeout=CHAT_TIMEOUT
        )
        log.info("Sent chat message '%s'", message)

    # ---------- scrolling / upcoming activities ----------
    def scroll_down(self):
        self._ensure_batch_details()
        self.scroll_to_bottom()

    def validate_upcoming_activities(self):
        self._ensure_batch_details()
        self._require("upcoming", "Upcoming Activities section")

    # ---------- batch members / student profile ----------
    def open_batch_members(self):
        self._ensure_batch_details()
        self._scroll_to_top()
        self._click("batch_members_tab", "Batch Members tab")
        self.pause(800)

    def open_first_student_profile(self):
        self._click("first_student_card", "first student card")
        self.wait_for_load("domcontentloaded", timeout=LONG_TIMEOUT)
        self._require("profile_information", "student profile details",
                      timeout=LONG_TIMEOUT)

    def open_profile_chat(self):
        self._require("profile_information", "Profile Information section")
        self._click("profile_chat_icon", "profile chat icon")
        self._wait_for_chat_screen()
        self._wait_for_chat_input()
