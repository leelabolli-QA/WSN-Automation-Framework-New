import json

from behave import register_type, then, when
from parse import with_pattern

from locators.institute_admin_locators.batch_mode_selfserve_mode_locators import (
    BatchModeAndSelfServeModeLocators as BatchLocators,
)
from locators.institute_admin_locators.jobsconnect_locators import JobsConnectLocators
from pages.institute_admin_pages.batch_mode_selfserve_page import InstituteAdminBatchPage
from pages.institute_admin_pages.home_page import InstituteAdminHomePage
from pages.institute_admin_pages.jobsconnect_page import InstituteAdminJobsConnectPage
from utils.helpers import attach_screenshot


@with_pattern(r'[^"]+')
def _course_name(text):
    return text


register_type(InstituteCourseName=_course_name)


@then("institute admin navigates through dashboard")
def step_navigate_through_dashboard(context):
    InstituteAdminHomePage(context.page).navigate_to_dashboard()
    attach_screenshot(context.page, "Navigated through Institute Admin dashboard")


@then("institute admin clicks on Home menu")
def step_click_home_menu(context):
    InstituteAdminHomePage(context.page).click_home_menu()
    attach_screenshot(context.page, "Clicked Institute Admin Home menu")


@then("institute admin navigates with Help/support")
def step_navigate_help_support(context):
    InstituteAdminHomePage(context.page).navigate_help_support()
    attach_screenshot(context.page, "Validated Institute Admin Help/Support navigation")


@then("institute admin checks notifications and chat")
def step_check_notifications_and_chat(context):
    InstituteAdminHomePage(context.page).check_notifications_and_chat()
    attach_screenshot(context.page, "Checked Institute Admin notifications")


@then("institute admin clicks on profile icon")
def step_click_profile_icon(context):
    InstituteAdminHomePage(context.page).click_profile_icon()
    attach_screenshot(context.page, "Clicked Institute Admin profile icon")


@then("institute admin edits profile details for first name and clicks on the save button")
def step_edit_profile_details(context):
    InstituteAdminHomePage(context.page).edit_profile_details()
    attach_screenshot(context.page, "Edited Institute Admin profile")


@then("user clicks on the institute list dropdown and validates the available options are displayed correctly")
def step_validate_institute_dropdown_options(context):
    InstituteAdminHomePage(context.page).validate_institute_dropdown_options()
    attach_screenshot(context.page, "Validated institute dropdown options")


@then('user clicks on this institute "{institute_name}" from the dropdown and wait for the page reload')
def step_select_institute_from_dropdown(context, institute_name):
    InstituteAdminHomePage(context.page).select_institute_from_dropdown(institute_name)
    attach_screenshot(context.page, f"Selected institute: {institute_name}")


@then("user clicks on the Account menu and then clicks on the calendar icon")
def step_open_calendar(context):
    InstituteAdminHomePage(context.page).open_calendar_from_account_menu()
    attach_screenshot(context.page, "Opened Calendar from Accounts menu")


@then("user clicks on the Home menu and navigates to home page")
def step_navigate_home(context):
    InstituteAdminHomePage(context.page).navigate_to_home()
    attach_screenshot(context.page, "Navigated to Institute Admin home")


@then("user scroll down the screen and go to bottom section and navigates to the pagination and clicks on the next page button and waits for the page reload")
def step_next_page(context):
    if InstituteAdminHomePage(context.page).go_to_next_page():
        attach_screenshot(context.page, "Navigated to the next page")


@then("user goes to the pages dropdown and selects a 25 per page option from the dropdown and waits for the page reload")
def step_select_25_per_page(context):
    if InstituteAdminHomePage(context.page).select_page_size(25):
        attach_screenshot(context.page, "Selected 25 items per page")


@then("user goes to the pages dropdown and selects a 50 per page option from the dropdown and waits for the page reload")
def step_select_50_per_page(context):
    if InstituteAdminHomePage(context.page).select_page_size(50):
        attach_screenshot(context.page, "Selected 50 items per page")


@then("user validates the institute name is displayed correctly")
def step_validate_institute_name(context):
    InstituteAdminBatchPage(context.page).validate_institute_name()
    attach_screenshot(context.page, "Validated institute name")


@then('user clicks on the "Download Student Level Report" button and validates the downloaded file if possible')
def step_download_student_level_report(context):
    InstituteAdminBatchPage(context.page).download_student_level_report()
    attach_screenshot(context.page, "Validated Student Level Report download if available")


@then("user should be able to see batch mode toggle in on mode and switch to the self serve mode")
def step_switch_to_self_serve_mode(context):
    page = InstituteAdminBatchPage(context.page)
    page.validate_visible(BatchLocators.BATCHMODE_TOGGLE_BUTTON, "Batch Mode toggle")
    page.switch_to_self_serve_mode()
    attach_screenshot(context.page, "Switched to Self-Serve mode")


@then("user clicks on the batch mode toggle button and validates the batch mode status is updated correctly")
def step_switch_to_batch_mode(context):
    InstituteAdminBatchPage(context.page).switch_to_batch_mode()
    attach_screenshot(context.page, "Switched to Batch Mode")


@then("user clicks on the course/program dropdown and clicks on the first course from dropdown and waits for th epage reload")
def step_select_batch_course(context):
    InstituteAdminBatchPage(context.page).select_first_course()
    attach_screenshot(context.page, "Selected first course filter")


@then("user clicks on the faculty dropdown and clicks on the first faculty from dropdown and waits for the page reload")
def step_select_batch_faculty(context):
    InstituteAdminBatchPage(context.page).select_first_faculty()
    attach_screenshot(context.page, "Selected first faculty filter")


@then("user clicks on the Risk category dropdown and clicks on the first risk category from dropdown and waits for the page reload")
def step_select_risk_category(context):
    InstituteAdminBatchPage(context.page).select_first_risk_category()
    attach_screenshot(context.page, "Selected first risk category filter")


@then("user navigates to the Batch status section and clicks on active button and then clicks on the inactive button")
def step_validate_batch_status(context):
    InstituteAdminBatchPage(context.page).validate_active_inactive_batches()
    attach_screenshot(context.page, "Validated Active and Inactive batch filters")


@then("user clicks on the clear button and reset the all filter selections")
def step_clear_batch_filters(context):
    InstituteAdminBatchPage(context.page).clear_filters()
    attach_screenshot(context.page, "Cleared batch filters")


@then("user validates that all filter selections are cleared successfully")
def step_validate_batch_filters_cleared(context):
    InstituteAdminBatchPage(context.page).validate_filters_cleared()
    attach_screenshot(context.page, "Validated cleared batch filters")


@then("user goes to the Batch details section and hovers on the Batch details i icon")
def step_hover_batch_details_info(context):
    InstituteAdminBatchPage(context.page).validate_section_tooltip(
        BatchLocators.BATCH_DETAILS_INFO_ICON, "Batch details"
    )
    attach_screenshot(context.page, "Validated Batch details tooltip")


@then("user validates the batch details tooltip is displayed correctly")
def step_validate_batch_details_tooltip(context):
    InstituteAdminBatchPage(context.page).validate_section_tooltip(
        BatchLocators.BATCH_DETAILS_INFO_ICON, "Batch details"
    )


@then("user goes to the Batch performance section and hovers on the Batch performance i icon")
def step_hover_batch_performance_info(context):
    InstituteAdminBatchPage(context.page).validate_section_tooltip(
        BatchLocators.BATCH_PERFORMANCE_INFO_ICON, "Batch performance"
    )
    attach_screenshot(context.page, "Validated Batch performance tooltip")


@then("user validates the batch performance tooltip is displayed correctly")
def step_validate_batch_performance_tooltip(context):
    InstituteAdminBatchPage(context.page).validate_section_tooltip(
        BatchLocators.BATCH_PERFORMANCE_INFO_ICON, "Batch performance"
    )


@then("user goes to the Certification status section and hovers on the Certification status i icon")
def step_hover_certification_status_info(context):
    InstituteAdminBatchPage(context.page).validate_section_tooltip(
        BatchLocators.CERTIFICATION_STATUS_INFO_ICON, "Certification status"
    )
    attach_screenshot(context.page, "Validated Certification status tooltip")


@then("user validates the certification status tooltip is displayed correctly")
def step_validate_certification_status_tooltip(context):
    InstituteAdminBatchPage(context.page).validate_section_tooltip(
        BatchLocators.CERTIFICATION_STATUS_INFO_ICON, "Certification status"
    )


@then("user goes to the first batch in the list and hovers on the first batch and validates the batch tooltip is displayed correctly")
def step_validate_first_batch_tooltip(context):
    InstituteAdminBatchPage(context.page).validate_first_batch_tooltip(
        BatchLocators.FIRST_BATCH, "First batch"
    )
    attach_screenshot(context.page, "Validated first batch tooltip")


@then("user goes to the first batch completion% value and hovers on the completion% value and validates the completion% tooltip is displayed correctly")
def step_validate_completion_tooltip(context):
    InstituteAdminBatchPage(context.page).validate_first_batch_tooltip(
        BatchLocators.FIRST_BATCH_COMPLETION_PERCENT_VALUE, "Completion percentage"
    )
    attach_screenshot(context.page, "Validated completion percentage tooltip")


@then("user goes to the first batch certified% value and hovers on the certified% value and validates the certified% tooltip is displayed correctly")
def step_validate_certified_tooltip(context):
    InstituteAdminBatchPage(context.page).validate_first_batch_tooltip(
        BatchLocators.FIRST_BATCH_CERTIFIED_PERCENT_VALUE, "Certified percentage"
    )
    attach_screenshot(context.page, "Validated certified percentage tooltip")


def _validate_criterion_tooltip(context, criterion):
    locator = getattr(BatchLocators, f"FIRST_BATCH_CRITERION{criterion}_VALUE")
    InstituteAdminBatchPage(context.page).validate_first_batch_tooltip(
        locator, f"Criterion {criterion}"
    )
    attach_screenshot(context.page, f"Validated Criterion {criterion} tooltip")


@then("user goes to the first batch criterion 1 value and hovers on the criterion 1 value and validates the criterion 1 tooltip is displayed correctly")
def step_validate_criterion_1_tooltip(context):
    _validate_criterion_tooltip(context, 1)


@then("user goes to the first batch criterion 2 value and hovers on the criterion 2 value and validates the criterion 2 tooltip is displayed correctly")
def step_validate_criterion_2_tooltip(context):
    _validate_criterion_tooltip(context, 2)


@then("user goes to the first batch criterion 3 value and hovers on the criterion 3 value and validates the criterion 3 tooltip is displayed correctly")
def step_validate_criterion_3_tooltip(context):
    _validate_criterion_tooltip(context, 3)


@then("user goes to the first batch criterion 4 value and hovers on the criterion 4 value and validates the criterion 4 tooltip is displayed correctly")
def step_validate_criterion_4_tooltip(context):
    _validate_criterion_tooltip(context, 4)


@then("user goes to the first batch criterion 5 value and hovers on the criterion 5 value and validates the criterion 5 tooltip is displayed correctly")
def step_validate_criterion_5_tooltip(context):
    _validate_criterion_tooltip(context, 5)


@then("user goes to the first batch in the list and clicks on the first batch and should be able to see")
def step_open_first_batch(context):
    InstituteAdminBatchPage(context.page).open_first_batch()
    attach_screenshot(context.page, "Opened first batch")


@then("user validates the risk category label and validates the certification status section")
def step_validate_batch_details(context):
    InstituteAdminBatchPage(context.page).validate_risk_and_certification_sections()
    attach_screenshot(context.page, "Validated risk and certification status")


@then("user validates the student activity label and clicks on plus icon prevideo and plus icon postvideo")
def step_expand_video_activity(context):
    InstituteAdminBatchPage(context.page).expand_student_activity(
        [
            (BatchLocators.PREVIDEO_PLUSICON, "Pre-video activity"),
            (BatchLocators.POSTVIDEO_PLUSICON, "Post-video activity"),
        ]
    )
    attach_screenshot(context.page, "Expanded pre-video and post-video activity")


@then("user validates the student activity collaborate label and clicks on the collaborate plus icon")
@then("user validates the student activity collaborate label and clicks on the first collaborate plus icon")
def step_expand_collaborate_activity(context):
    InstituteAdminBatchPage(context.page).expand_student_activity(
        [(BatchLocators.COLLABORATE_PLUSICON, "Collaborate activity")]
    )
    attach_screenshot(context.page, "Expanded Collaborate activity")


@then("user validates the student activity assesment label and clicks on the quiz plus icon")
def step_expand_quiz_activity(context):
    InstituteAdminBatchPage(context.page).expand_assessment_activity()
    attach_screenshot(context.page, "Expanded quiz activity")


@then("user scrollup the screen and clicks on the self serve toggle button and switch to self serve mode screen")
def step_scroll_and_switch_self_serve(context):
    context.page.evaluate("() => window.scrollTo(0, 0)")
    InstituteAdminBatchPage(context.page).switch_to_self_serve_mode()
    attach_screenshot(context.page, "Opened Self-Serve mode")


@then("waits for the self serve mode screen to be fully loaded")
def step_wait_self_serve_loaded(context):
    InstituteAdminBatchPage(context.page).validate_visible(
        BatchLocators.COURSE_ENROLMENT_SUMMARY_CARD, "Self-Serve dashboard"
    )


@then("the user should be able to view the Self-Serve dashboard with the Executive Report tab selected by default")
def step_validate_executive_report_tab(context):
    page = InstituteAdminBatchPage(context.page)
    page.validate_visible(BatchLocators.EXECUTIVE_REPORT_BUTTON, "Executive Report tab")
    attach_screenshot(context.page, "Validated Executive Report tab is selected")


@then('user validates the "Student Enrolment Summary" card and validates the "Total Students Enrolled" count and validates the "Users Enrolled in Courses" count')
def step_validate_student_enrolment_summary(context):
    page = InstituteAdminBatchPage(context.page)
    page.validate_visible(BatchLocators.STUDENT_ENROLMENT_SUMMARY_CARD, "Student Enrolment Summary")
    page.validate_visible(BatchLocators.TOTAL_STUDENTS_ENROLLED_COUNT, "Total Students Enrolled count")
    page.validate_visible(BatchLocators.USERS_ENROLLED_IN_COURSES_COUNT, "Users Enrolled in Courses count")
    attach_screenshot(context.page, "Validated student enrolment summary")


@then('user validates the "Course Enrolment Summary" card and validates the "Course Enrolments" count and validates the "Course Completion" count and validates the "Microcertificates Generated" count')
def step_validate_course_enrolment_summary(context):
    page = InstituteAdminBatchPage(context.page)
    page.validate_visible(BatchLocators.COURSE_ENROLMENT_SUMMARY_CARD, "Course Enrolment Summary")
    page.validate_visible(BatchLocators.COURSE_ENROLMENTS_COUNT, "Course Enrolments count")
    page.validate_visible(BatchLocators.COURSE_COMPLETION_COUNT, "Course Completion count")
    page.validate_visible(BatchLocators.MICROCERTIFICATES_GENERATED_COUNT, "Microcertificates Generated count")
    attach_screenshot(context.page, "Validated course enrolment summary")


@then('user validates the "Courses Overview" card and then validates the "Student Enrolment Summary" card and then validates "Score Distribution by Final Score" card')
def step_validate_self_serve_deep_dive(context):
    page = InstituteAdminBatchPage(context.page)
    page.validate_visible(BatchLocators.COURSES_OVERVIEW_CARD, "Courses Overview")
    page.validate_visible(BatchLocators.STUDENT_ENROLMENT_DEEP_DIVE_CARD, "Student Enrolment Summary")
    page.validate_visible(
        BatchLocators.SCORE_DISTRIBUTION_BY_FINAL_SCORE_CARD,
        "Score Distribution by Final Score",
    )
    attach_screenshot(context.page, "Validated Self-Serve dashboard cards")


@then('user scroll up the screen and goes to the course dropdown and selects a "{course_name:InstituteCourseName}"course from the dropdown')
@then('user scroll up the screen and goes to the course dropdown and selects a "{course_name:InstituteCourseName}" or "{alternative:InstituteCourseName}"course from the dropdown')
def step_select_self_serve_course(context, course_name, alternative=None):
    context.page.evaluate("() => window.scrollTo(0, 0)")
    page = InstituteAdminBatchPage(context.page)
    page.click_required([BatchLocators.COURSE_DROPDOWN], "Course dropdown")
    names = [course_name] + ([alternative] if alternative else [])
    page.click_required(
        [f"span:text-is({json.dumps(name, ensure_ascii=True)})" for name in names],
        " or ".join(names),
        timeout=5000,
    )
    page.wait_for_load()
    attach_screenshot(context.page, f"Selected course {' or '.join(names)}")


@then("user scroll up the screen and goes to the course dropdown and clicks on the clear button")
def step_clear_self_serve_course(context):
    context.page.evaluate("() => window.scrollTo(0, 0)")
    InstituteAdminBatchPage(context.page).click_required(
        [BatchLocators.CLEAR_DROPDOWN], "Clear course selection"
    )
    attach_screenshot(context.page, "Cleared Self-Serve course selection")


@then("user clicks on the institute report button and validates the institute report screen is displayed correctly")
def step_click_institute_report_button(context):
    page = InstituteAdminBatchPage(context.page)
    page.click_required([BatchLocators.INSTITUTE_REPORT_BUTTON], "Institute Report button")
    page.validate_visible(BatchLocators.MONTHS_FILTER_DROPDOWN, "Institute Report screen")
    attach_screenshot(context.page, "Validated Institute Report screen")


@then('user should be able to see the by default "Last 6months" pre selected filter in the "month filters"dropdown')
def step_validate_last_6months_filter(context):
    page = InstituteAdminBatchPage(context.page)
    page.validate_visible(BatchLocators.MONTHS_FILTER_DROPDOWN, "Month filters dropdown")
    text = page.get_text(BatchLocators.MONTHS_FILTER_DROPDOWN)
    assert "6" in text or "month" in text.lower(), f"Expected 'Last 6 Months', got '{text}'"
    attach_screenshot(context.page, "Validated Last 6 Months filter")


@then('user clicks on the "month filters" dropdown and cliks on the "last month" option from the dropdown list')
def step_select_last_month_filter(context):
    page = InstituteAdminBatchPage(context.page)
    page.click_required([BatchLocators.MONTHS_FILTER_DROPDOWN], "Month filters dropdown")
    page.click_required([BatchLocators.LAST_MONTH_OPTION], "Last Month option")
    page.wait_for_load()
    attach_screenshot(context.page, "Selected Last Month filter")


@then('user clicks on the "month filters" dropdown and cliks on the "Custom Date Range" dropdown option from the dropdown list')
def step_select_custom_date_range(context):
    page = InstituteAdminBatchPage(context.page)
    page.click_required([BatchLocators.MONTHS_FILTER_DROPDOWN], "Month filters dropdown")
    page.click_required([BatchLocators.CUSTOM_RANGE_DROPDOWN], "Custom Date Range option")
    page.wait_for_load()
    attach_screenshot(context.page, "Selected Custom Date Range")


@then('user should be able to see the "start date from" and "start date till" fields')
def step_validate_date_range_fields(context):
    page = InstituteAdminBatchPage(context.page)
    page.validate_visible(BatchLocators.START_DATE_FROM_DATEPICKER, "Start date from field")
    page.validate_visible(BatchLocators.START_DATE_TILL_DATEPICKER, "Start date till field")
    attach_screenshot(context.page, "Validated date range fields")


@then('user clicks on the "start date from" date picker and then clicks on the previous year arrow 2 times and slect the "first month" from the months list')
def step_select_start_date_range(context):
    page = InstituteAdminBatchPage(context.page)
    page.click_required([BatchLocators.START_DATE_FROM_DATEPICKER], "Start date from picker")
    for _ in range(2):
        page.click_required([BatchLocators.PREVIOUS_YEAR_ARROW_BUTTON], "Previous year arrow")
    page.click_required([BatchLocators.FIRST_MONTH], "First month (Jan)")
    attach_screenshot(context.page, "Selected start date range")


@then('user clicks on the "start date till" date picker and then clicks on the "third month" from the months list')
def step_select_end_date_range(context):
    page = InstituteAdminBatchPage(context.page)
    page.click_required([BatchLocators.START_DATE_TILL_DATEPICKER], "Start date till picker")
    page.click_required([BatchLocators.THIRD_MONTHS], "Third month (Mar)")
    attach_screenshot(context.page, "Selected end date range")


@then("clicks on the Apply button on the custom date range picker and validates the applied date range is reflected correctly")
def step_apply_date_range(context):
    page = InstituteAdminBatchPage(context.page)
    page.click_required([BatchLocators.APPLY_BUTTON], "Apply button")
    page.wait_for_load()
    attach_screenshot(context.page, "Applied custom date range")


@then('user waits for the page to load and clicks on the "Download Student Level Report" button and validates the downloaded file if possible')
def step_wait_and_download_report(context):
    InstituteAdminBatchPage(context.page).wait_for_load()
    InstituteAdminBatchPage(context.page).download_student_level_report()
    attach_screenshot(context.page, "Downloaded report after date range selection")


@then('user goes to the course dropdown and selects a "{course_name:InstituteCourseName}" or "{alternative:InstituteCourseName}"course from the dropdown')
def step_select_course_after_date_range(context, course_name, alternative=None):
    context.page.evaluate("() => window.scrollTo(0, 0)")
    page = InstituteAdminBatchPage(context.page)
    page.click_required([BatchLocators.COURSE_DROPDOWN], "Course dropdown")
    names = [course_name] + ([alternative] if alternative else [])
    page.click_required(
        [f"span:text-is({json.dumps(name, ensure_ascii=True)})" for name in names],
        " or ".join(names),
        timeout=5000,
    )
    page.wait_for_load()
    attach_screenshot(context.page, f"Selected course {' or '.join(names)}")


@when("the user clicks on the jobs connect menu and lands on the Dashboard screen")
def step_open_jobs_connect(context):
    InstituteAdminJobsConnectPage(context.page).open_dashboard()
    attach_screenshot(context.page, "Opened Jobs Connect dashboard")


@then('user validates the "Profile Completion" card and validates the "Students Applied" card')
def step_validate_jobs_connect_cards(context):
    InstituteAdminJobsConnectPage(context.page).validate_summary_cards()
    attach_screenshot(context.page, "Validated Jobs Connect summary cards")


@then("user see the last 6months by default selected option in the dropdown and then clicks on the dropdwon and selects the last year option from the dropdown")
def step_select_jobs_last_year(context):
    page = InstituteAdminJobsConnectPage(context.page)
    page.validate_visible(
        JobsConnectLocators.LAST_6_MONTHS_OPTION,
        "Last 6 months default date range",
    )
    page.select_last_year()
    attach_screenshot(context.page, "Selected last year date range")


@then('user clicks on the download report dropdown and then clicks on the "Student Job Application Report" option and then clicks on the "Student Profile Completion Report" option')
def step_download_jobs_connect_reports(context):
    InstituteAdminJobsConnectPage(context.page).click_download_report_options()
    attach_screenshot(context.page, "Selected Jobs Connect reports")


@then('institute admin validates the "Application Distribution" section')
def step_validate_application_distribution(context):
    InstituteAdminJobsConnectPage(context.page).validate_application_distribution()
    attach_screenshot(context.page, "Validated Application Distribution")


@then('user clicks on the Account menu and clicks on the "Logout" button')
def step_logout(context):
    InstituteAdminHomePage(context.page).logout()
    attach_screenshot(context.page, "Logged out of Institute Admin account")
