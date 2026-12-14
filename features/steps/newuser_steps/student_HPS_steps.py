from behave import given, then, when

from pages.Newuser.student_CA_page import StudentCAPage
from pages.Newuser.student_HPS_page import StudentHPSPage, parse_levels
from pages.login_page import LoginPage

_POSITIONS = {"first": 1, "second": 2, "third": 3, "last": "last"}


def _hps(context) -> StudentHPSPage:
    if getattr(context, "student_hps_page", None) is None or context.student_hps_page.page is not context.page:
        context.student_hps_page = StudentHPSPage(context.page)
    return context.student_hps_page


# ----- navigation ----------------------------------------------------------
@given("user on Home page")
def step_user_on_home_page(context):
    LoginPage(context.page).wait_for_home_page()
    StudentCAPage(context.page).click_completion_popup_close_button()


@given("user on Job connect details screen")
def step_user_on_job_connect_screen(context):
    _hps(context).ensure_job_connect_screen()


@when('the user clicks on the accounts icon and then navigates to the "{section}" section')
def step_open_join_a_batch(context, section):
    _hps(context).open_join_a_batch_section()


@when('then enter this batch key "{batch_key}" in input field and clicks on Enroll button')
def step_enroll_with_batch_key(context, batch_key):
    _hps(context).enroll_with_batch_key(batch_key)


@when("then refresh the screen")
def step_refresh_screen(context):
    _hps(context).refresh_screen()


@when("the user clicks on the profile icon and navigates to the profile screen")
def step_open_profile(context):
    _hps(context).open_profile_screen()


@then("the user should see the Job connect details section")
def step_see_job_connect_section(context):
    _hps(context).validate_job_connect_section()


@then("the user should be able to edit the Job connect details")
def step_can_edit_job_connect(context):
    _hps(context).validate_job_connect_editable()


@when('the user navigates to the "{section}" section and clicks on the complete this step button')
@then('user navigates to the "{section}" section and clicks on the complete this step button')
@then('user should see the "{section}" section and click on the complete this step button')
def step_open_section(context, section):
    _hps(context).open_section(section)


@then('user scroll up the screen and navigates to the "{section}" section and clicks on the complete this step button')
def step_scroll_up_and_open_section(context, section):
    _hps(context).scroll_up_and_open_section(section)


# ----- generic buttons -----------------------------------------------------
@then("user should click on the submit button")
def step_click_submit(context):
    _hps(context).click_submit()


@then("user should click on the update button")
def step_click_update(context):
    _hps(context).click_update()


@then('user clicks on the "{button}" button')
@then('user should click on the "{button}" button')
def step_click_named_button(context, button):
    # newuser.feature's Try scenarios write 'user clicks on the "Let me enter
    # my job role" option and clicks on the "next" button', which this greedy
    # pattern also matches - hand those to the Try flow.
    from pages.Newuser.try_activity_page import TryActivityPage
    if TryActivityPage.owns(context):
        TryActivityPage.for_page(context.page).click_button(button)
        return
    _hps(context).click_button_by_name(button)


# ----- location preference -------------------------------------------------
@then('user should search with "{city}" and select it from the search results')
def step_search_city(context, city):
    _hps(context).search_and_select_city(city)


@then('the user should see the selected location in the "{section}" input section')
@then('the user should see the selected location in the "{section}" section')
@then('the user should see the updated location in the "{section}" section')
def step_see_location(context, section):
    _hps(context).validate_location_in_section(section)


@then('the user should see a selected location in the "{section}" section and edit update button should be visible for this section')
def step_see_location_and_edit(context, section):
    page = _hps(context)
    page.validate_location_in_section(section)
    page.validate_section_completed(section)


@then('user should be able to edit the "{section}" section and update the location to "{city}"')
def step_update_location(context, section, city):
    _hps(context).update_location(section, city)


# ----- work type preferences -----------------------------------------------
@then('user should see the available work type options under "{label}" dropdown')
def step_see_work_types(context, label):
    _hps(context).validate_work_type_options()


@then("the user should be able to select first 3 presuggested work type options and click on the save button")
def step_select_first_three_work_types(context):
    _hps(context).select_work_types([1, 2, 3])


@then("the user should see the selected work type preferences and edit update button should be visible for this section")
def step_see_selected_work_types(context):
    _hps(context).validate_section_completed("Work Type Preferences")


@then('user should be able to edit the "{section}" section and add the next 2(4th and 5th work types) presuggested work type options from dropdown and click on the save button')
def step_add_next_work_types(context, section):
    page = _hps(context)
    page.edit_section(section)
    page.select_work_types([4, 5])


@then('the user should see the updated work type preferences in the "{section}" section')
def step_see_updated_work_types(context, section):
    _hps(context).validate_section_completed(section)


# ----- education details ---------------------------------------------------
@then('user should see the available education options under "{label}" list')
def step_see_education_options(context, label):
    _hps(context).validate_options_visible(label)


@then('user should select the "{option}" option from the list and click on the update button')
def step_select_education_and_update(context, option):
    page = _hps(context)
    page.select_option_button(option)
    page.click_update()


@then('user should see the selected education details in the "{section}" section')
@then('user should be able to see the updated education details in the "{section}" section')
def step_see_education_details(context, section):
    _hps(context).validate_section_completed(section)


@then('user should be able to edit the "{section}" section and update the education qualification with "{qualification}"')
def step_edit_education(context, section, qualification):
    page = _hps(context)
    page.edit_section(section)
    page.select_option_button(qualification)


@then("user should be able to see the Select course type field with available course options")
def step_see_course_type(context):
    _hps(context).validate_course_type_field()


@then("user should be able to select third course type from the available options")
def step_select_third_course(context):
    _hps(context).select_third_course_type()


@then('user should select the first pre populated specialization from the available options under "{label}" list')
def step_select_first_specialization(context, label):
    _hps(context).select_first_specialization()


# ----- work experience -----------------------------------------------------
@then('user should see the available work experience options under "{label}" list and user should select the "{option}" option from the list and click on the update button')
def step_select_work_experience(context, label, option):
    page = _hps(context)
    page.validate_options_visible(label)
    page.select_option_button(option)
    page.click_update()


@then('user should see the selected work experience details in the "{section}" section')
@then('user should be able to see the updated work experience details in the "{section}" section')
def step_see_work_experience_details(context, section):
    _hps(context).validate_section_completed(section)


@then('user should be able to edit the "{section}" section and update the work experience with "{option}" option')
def step_edit_work_experience(context, section, option):
    page = _hps(context)
    page.edit_section(section)
    page.select_option_button(option)


@then('user should select the experience type as "{experience_type}" from the pre suggested list')
@then('user select the experience type as "{experience_type}" from the pre suggested list')
@then('user selects the experience type as "{experience_type}" from the pre suggested list')
def step_select_experience_type(context, experience_type):
    _hps(context).select_experience_type(experience_type)


@then("user should select the start date with {month} month and {year} year from the dropdown")
@then("user selects the start date with {month} month and {year} year from the dropdown")
def step_select_start_date(context, month, year):
    _hps(context).select_date("start", _POSITIONS[month], _POSITIONS[year])


@then("user should select the start date with {month} month from the dropdown and {year} year from the dropdown")
def step_select_start_date_split(context, month, year):
    _hps(context).select_date("start", _POSITIONS[month], _POSITIONS[year])


@then("user should select the end date with last month and last year from the dropdown")
def step_select_end_date(context):
    # The latest year is the first entry of the year dropdown.
    _hps(context).select_date("end", "last", 1)


@then('user should add the company name as "{company}" for the work experience and add the job title as "{title}"')
def step_add_company_and_title(context, company, title):
    _hps(context).add_company_and_title(company, title)


@then("user should clicks on the Add experience button")
def step_click_add_experience(context):
    _hps(context).click_add_experience()


@then('user should see the added work experience under the "{section}" section')
def step_see_added_experience(context, section):
    _hps(context).validate_work_experience_added(section)


@then("user clicks on the currently working checkbox")
def step_currently_working(context):
    _hps(context).tick_currently_working()


# ----- language proficiency ------------------------------------------------
@then('user should see the available language proficiency options under "{label}" list and user should select the "{language}" option from the dropdown list and add the "{levels}" proficiency level')
def step_add_first_language(context, label, language, levels):
    _hps(context).add_language(1, language=language, levels=parse_levels(levels))


@then('user should see the selected language proficiency details in the "{section}" section')
@then('user should be able to see the updated language proficiency details in the "{section}" section')
def step_see_language_details(context, section):
    _hps(context).validate_section_completed(section)


@then('user should be able to edit the "{section}" section and click on the add langauge button')
def step_edit_and_add_language(context, section):
    page = _hps(context)
    page.edit_section(section)
    page.click_add_language()


@then("select second language from dropdown and add the language proficiency as read , write only")
def step_add_second_language(context):
    _hps(context).add_language(3, language_position=2, levels=["Read", "Write"])


# ----- resume --------------------------------------------------------------
@then("user should select the resume file from the file picker")
def step_select_resume(context):
    _hps(context).upload_resume()


@then('user should go up and clicks on the the "{tab}" tab')
def step_go_up_and_click_tab(context, tab):
    _hps(context).go_up_and_click_tab(tab)


@then('user should see the "{popup}" popup and click on the "{button}" button')
def step_popup_and_click(context, popup, button):
    _hps(context).validate_popup_and_click(popup, button)


@then('user should see the uploaded resume details in the "{section}" section')
@then('user should see the selected resume file name displayed in the "{section}" section')
def step_see_uploaded_resume(context, section):
    _hps(context).validate_resume_uploaded(section)


# ----- terms and conditions ------------------------------------------------
@then('user should see the terms and conditions and click on the "{checkbox}" checkbox')
def step_accept_terms(context, checkbox):
    _hps(context).accept_terms()


@then('user should see the "{button}" button in enable mode')
def step_button_enabled(context, button):
    _hps(context).validate_button_enabled(button)


@then('user should see the "{message}" consent message with "{status}" completion status bar')
def step_see_consent_message(context, message, status):
    _hps(context).validate_consent_message(message, status)


@then("user should be able to proceed to the next step in the Job connect details screen")
def step_proceed_after_consent(context):
    _hps(context).validate_can_proceed()


@then('user should be able to see the "View Job Openings" button and click on it')
def step_view_job_openings(context):
    _hps(context).click_view_job_openings()


@then("user should see the list of available job openings and click on the first job card")
def step_first_job_card(context):
    new_page = _hps(context).click_first_job_card()
    if new_page is not None:
        context.page = new_page


@then('user should see the "Apply" button and click on it')
def step_apply(context):
    _hps(context).click_apply()


@then('user should see the "Submit Application" button and click on it')
def step_submit_application(context):
    _hps(context).click_submit_application()


@then("user clicks on the home menu in header")
def step_home_menu(context):
    _hps(context).click_home_menu()
