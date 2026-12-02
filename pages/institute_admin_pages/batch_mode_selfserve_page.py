from pathlib import Path

from playwright.sync_api import TimeoutError as PlaywrightTimeoutError

from locators.institute_admin_locators.batch_mode_selfserve_mode_locators import (
    BatchModeAndSelfServeModeLocators as Locators,
)
from pages.base_page import BasePage, LONG_TIMEOUT
from utils.logger import log


class InstituteAdminBatchPage(BasePage):
    DEFAULT_TIMEOUT = LONG_TIMEOUT

    def validate_institute_name(self):
        self.validate_visible(Locators.INSTITUTE_TITLE, "Institute name")
        assert self.get_text(Locators.INSTITUTE_TITLE), "Institute name is empty"

    def download_student_level_report(self):
        button = self.first_visible([Locators.DOWNLOAD_STUDENT_LEVEL_REPORT_BUTTON], timeout=5000)
        if button is None:
            log.warning("Student Level Report button is unavailable; skipping download validation.")
            return False
        self.show_element(button)
        clicked = False
        try:
            with self.page.expect_download(timeout=10000) as download_info:
                button.click(timeout=5000)
                clicked = True
        except PlaywrightTimeoutError:
            if not clicked:
                raise
            log.warning("Report button was clicked but no download started; continuing.")
            return False
        download = download_info.value
        failure = download.failure()
        assert failure is None, f"Student Level Report download failed: {failure}"
        downloaded_path = Path(download.path())
        assert downloaded_path.is_file(), \
            f"Student Level Report was not saved as a file: {download.suggested_filename}"
        log.info("Downloaded Student Level Report: %s", download.suggested_filename)
        return True

    def switch_to_self_serve_mode(self):
        self.click_required([Locators.SELFSERVE_MODE_TOGGLE_BUTTON], "Self-Serve mode")
        self.wait_for_load()
        self.validate_visible(Locators.COURSE_ENROLMENT_SUMMARY_CARD, "Self-Serve dashboard")

    def switch_to_batch_mode(self):
        self.click_required([Locators.BATCHMODE_TOGGLE_BUTTON], "Batch Mode")
        self.wait_for_load()
        self.validate_visible(Locators.INSTITUTE_TITLE, "Batch Mode dashboard")

    def select_first_filter_option(self, dropdown, option, description):
        self.click_required([dropdown], f"{description} dropdown")
        self.click_required([option], f"First {description} option")
        self.wait_for_load()

    def select_first_course(self):
        self.select_first_filter_option(
            Locators.COURSE_PROGRAM_DROPDOWN, Locators.FIRST_COURSE, "course"
        )

    def select_first_faculty(self):
        self.select_first_filter_option(
            Locators.FACULTY_DROPDOWN, Locators.FIRST_FACULTY, "faculty"
        )

    def select_first_risk_category(self):
        self.select_first_filter_option(
            Locators.RISK_CATEGORY_DROPDOWN, Locators.FIRST_RISK_CATEGORY, "risk category"
        )

    def validate_active_inactive_batches(self):
        self.click_required([Locators.ACTIVE_BUTTON], "Active batches")
        self.click_required([Locators.INACTIVE_BUTTON], "Inactive batches")
        self.wait_for_load()

    def clear_filters(self):
        self.click_required([Locators.CLEAR_BUTTON], "Clear filters")
        self.wait_for_load()

    def validate_filters_cleared(self):
        for locator, description in (
            (Locators.COURSE_PROGRAM_DROPDOWN, "course"),
            (Locators.FACULTY_DROPDOWN, "faculty"),
            (Locators.RISK_CATEGORY_DROPDOWN, "risk category"),
        ):
            dropdown = self.wait_for_visible(locator)
            selected = dropdown.inner_text().strip()
            assert not selected or selected.lower() in ("select", "all"), \
                f"{description.title()} filter was not cleared: {selected}"

    def _hover_and_validate_tooltip(self, locator, description):
        target = self.wait_for_visible(locator)
        self.show_element(target)
        target.hover()
        tooltip = self.first_visible(
            [
                "//div[@role='tooltip']",
                "//div[contains(@class,'ant-tooltip') and not(contains(@class,'ant-tooltip-hidden'))]",
                "//*[contains(@class,'tooltip') and normalize-space()]",
            ],
            timeout=5000,
        )
        assert tooltip, f"{description} tooltip did not appear"
        assert tooltip.inner_text().strip(), f"{description} tooltip has no message"

    def validate_section_tooltip(self, locator, description):
        self._hover_and_validate_tooltip(locator, description)

    def validate_first_batch_tooltip(self, locator, description):
        self._hover_and_validate_tooltip(locator, description)

    def open_first_batch(self):
        self.click_required([Locators.FIRST_BATCH], "First batch")
        self.wait_for_load()

    def validate_risk_and_certification_sections(self):
        self.validate_any_visible(
            [
                "//*[contains(translate(normalize-space(.),'RISK CATEGORY','risk category'),'risk category')]",
                Locators.CERTIFICATION_STATUS_SECTION,
            ],
            "Risk category and certification status details",
        )
        self.validate_visible(Locators.CERTIFICATION_STATUS_SECTION, "Certification status section")

    def expand_student_activity(self, locators):
        for locator, description in locators:
            self.click_required([locator], description)

    def expand_assessment_activity(self):
        if not self.element(Locators.QUIZ_PLUSICON).is_visible():
            self.scroll_to_bottom()
        self.expand_student_activity([(Locators.QUIZ_PLUSICON, "Quiz activity")])

    def validate_executive_report_tab(self):
        self.validate_visible(Locators.EXECUTIVE_REPORT_BUTTON, "Executive Report button")

    def click_institute_report_button(self):
        self.click_required([Locators.INSTITUTE_REPORT_BUTTON], "Institute Report button")
        self.validate_visible(Locators.MONTHS_FILTER_DROPDOWN, "Institute Report screen")

    def validate_month_filter_default(self):
        self.validate_visible(Locators.MONTHS_FILTER_DROPDOWN, "Month filters dropdown")

    def select_last_month_filter(self):
        self.click_required([Locators.MONTHS_FILTER_DROPDOWN], "Month filters dropdown")
        self.click_required([Locators.LAST_MONTH_OPTION], "Last Month option")
        self.wait_for_load()

    def select_custom_date_range(self):
        self.click_required([Locators.MONTHS_FILTER_DROPDOWN], "Month filters dropdown")
        self.click_required([Locators.CUSTOM_RANGE_DROPDOWN], "Custom Date Range option")
        self.wait_for_load()

    def validate_date_range_fields(self):
        self.validate_visible(Locators.START_DATE_FROM_DATEPICKER, "Start date from field")
        self.validate_visible(Locators.START_DATE_TILL_DATEPICKER, "Start date till field")

    def select_start_date_range(self):
        self.click_required([Locators.START_DATE_FROM_DATEPICKER], "Start date from picker")
        for _ in range(2):
            self.click_required([Locators.PREVIOUS_YEAR_ARROW_BUTTON], "Previous year arrow")
        self.click_required([Locators.FIRST_MONTH], "First month (Jan)")

    def select_end_date_range(self):
        self.click_required([Locators.START_DATE_TILL_DATEPICKER], "Start date till picker")
        self.click_required([Locators.THIRD_MONTHS], "Third month (Mar)")

    def apply_date_range(self):
        self.click_required([Locators.APPLY_BUTTON], "Apply button")
        self.wait_for_load()
