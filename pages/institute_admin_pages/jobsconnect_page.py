from locators.institute_admin_locators.jobsconnect_locators import JobsConnectLocators
from pages.base_page import BasePage, LONG_TIMEOUT


class InstituteAdminJobsConnectPage(BasePage):
    DEFAULT_TIMEOUT = LONG_TIMEOUT

    def open_dashboard(self):
        self.click_required([JobsConnectLocators.JOBS_CONNECT_MENU], "Jobs Connect menu")
        self.validate_visible(JobsConnectLocators.DASHBOARD_SCREEN, "Jobs Connect dashboard")

    def validate_summary_cards(self):
        self.validate_visible(JobsConnectLocators.PROFILE_COMPLETION_CARD, "Profile Completion card")
        self.validate_visible(JobsConnectLocators.STUDENTS_APPLIED_CARD, "Students Applied card")

    def select_last_year(self):
        selected_range = self.get_text(JobsConnectLocators.LAST_6_MONTHS_OPTION).lower()
        assert "6" in selected_range and "month" in selected_range, \
            f"Expected the last 6 months as the default date range, got '{selected_range}'"
        self.click_required([JobsConnectLocators.LAST_6_MONTHS_OPTION], "Date range dropdown")
        self.click_required([JobsConnectLocators.LAST_YEAR_OPTION], "Last 1 Year option")
        self.wait_for_load()

    def click_download_report_options(self):
        self.click_required([JobsConnectLocators.DOWNLOAD_REPORT_DROPDOWN], "Download report dropdown")
        self.click_required(
            [JobsConnectLocators.STUDENT_JOB_APPLICATION_REPORT_OPTION],
            "Student Job Application Report option",
        )
        self.click_required([JobsConnectLocators.DOWNLOAD_REPORT_DROPDOWN], "Download report dropdown")
        self.click_required(
            [JobsConnectLocators.STUDENT_PROFILE_COMPLETION_REPORT_OPTION],
            "Student Profile Completion Report option",
        )

    def validate_application_distribution(self):
        self.validate_visible(
            JobsConnectLocators.APPLICATION_DISTRIBUTION_SECTION,
            "Application Distribution section",
        )
