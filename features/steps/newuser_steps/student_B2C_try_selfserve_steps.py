from behave import given, when, then

from pages.Newuser.student_B2C_try_selfserve_page import (
    StudentB2CAndTrySelfServePage,
)
from pages.login_page import LoginPage


def _page(context):
    if not hasattr(context, "student_b2c_try_selfserve_page"):
        context.student_b2c_try_selfserve_page = StudentB2CAndTrySelfServePage(
            context.page
        )
    return context.student_b2c_try_selfserve_page


@given("the user is on the home page")
def user_is_on_home_page(context):
    LoginPage(context.page).wait_for_home_page()
    _page(context).verify_home_page()


@when('the user opens the "{label}" card')
def open_course_programs_card(context, label):
    if label != "Courses & Programs":
        raise ValueError(f"Unsupported card: {label}")
    _page(context).open_courses_programs()


@then("the B2C user should be able to see the 3 course categories with courses count and radio buttons")
def verify_course_categories(context):
    _page(context).verify_course_categories()


@then('the "{popup}" popup should be displayed')
def verify_personalise_popup(context, popup):
    if popup != "Personalise Your Learning":
        raise ValueError(f"Unsupported popup: {popup}")
    _page(context).verify_personalise_popup()


@then("user should be able to click on the first course category to view the courses within each category")
@then("then user should be able to click on the first course category to view the courses within each category")
def open_first_course_category(context):
    _page(context).open_first_category()


@then("user clicks on the back arrow button and redirects to the course categories list popup")
def return_to_course_category_list(context):
    _page(context).return_to_category_list()


@then("user selects the second course category to view the courses within that category")
def open_second_course_category(context):
    _page(context).open_second_category()


@then('user clicks on the "{popup}" popup close button')
def close_personalise_popup(context, popup):
    if popup != "Personalise Your Learning":
        raise ValueError(f"Unsupported popup: {popup}")
    _page(context).close_personalise_popup()


@then("user lands on the home page")
def verify_home_page(context):
    _page(context).verify_home_page()


@then('user lands on the courses&programs details screen and then user clicks on the "{label}" button')
@then('user lands on the programs & courses  details screen and then user clicks on the "{label}" button')
def open_personalise_from_course_details(context, label):
    if label != "Personalise Your Learning":
        raise ValueError(f"Unsupported course details button: {label}")
    _page(context).open_personalise_from_details()


@then('user click on the first course category to view the courses within that category and selects the "{level}"level from list as preference')
def choose_preference_level(context, level):
    if level.casefold() != "vocational student":
        raise ValueError(f"Unsupported preference level: {level}")
    _page(context).select_vocational_student_preference()


@then('the user clicks on "{label}" button in the popup')
def submit_preference_popup(context, label):
    if label != "Submit":
        raise ValueError(f"Unsupported popup button: {label}")
    _page(context).submit_preferences()


@then('user validates the "{popup}" popup')
def verify_personalising_popup(context, popup):
    if popup.casefold() != "personalising your learning":
        raise ValueError(f"Unsupported popup: {popup}")
    _page(context).verify_personalising_popup()


@then("user should land on the courses&programs details screen")
@then("user should land on the programs & courses details screen")
def verify_courses_programs_details(context):
    _page(context).verify_recommendations_section()


@then('user validates the "{section}" section')
def verify_recommendation_section(context, section):
    if section != "Programs & Courses recommended based on preferences":
        raise ValueError(f"Unsupported section: {section}")
    _page(context).verify_recommendations_section()


@then('user validates the courses and programs listed under the "{section}" section')
@then('user validates the programs & courses listed under the "{section}" section')
def verify_recommended_courses_programs(context, section):
    if section != "Programs & Courses recommended based on preferences":
        raise ValueError(f"Unsupported section: {section}")
    _page(context).verify_recommended_items()


@then('user validates the your preferences are correctly applied in the "{section}" section')
def verify_preferences_applied(context, section):
    if section != "Programs & Courses recommended based on preferences":
        raise ValueError(f"Unsupported section: {section}")
    _page(context).verify_preferences_applied()


@given("the user is on the courses&programs details screen")
def user_is_on_courses_programs_details(context):
    _page(context).verify_recommendations_section()


@when("the user clicks on the language dropdown")
def click_language_dropdown(context):
    _page(context).open_language_dropdown()


@then('the user should see the available languages in the sequence like "{first_language}", "{second_language}", etc.')
def verify_language_sequence(context, first_language, second_language):
    if (first_language, second_language) != ("English", "Spanish"):
        raise ValueError("This feature expects English followed by Spanish")
    _page(context).verify_language_options()


@when("the user selects a language from the dropdown")
@then("the user selects a language from the dropdown")
def select_available_language(context):
    _page(context).select_language("Spanish")


@then("the user validates that the courses and programs are displayed in the selected language")
def verify_selected_language(context):
    _page(context).verify_selected_language_content("Spanish")


@then("user  clicks on the scroll bar arrow to view more courses and programs")
@then("user clicks on the scroll bar arrow to view more courses and programs")
@then('user clicks on the "next slide" arrow to view more courses and programs')
def show_more_course_program_recommendations(context):
    _page(context).show_more_recommendations()


@when("the user selects back the English language")
@then("the user selects back the English language")
def select_english_language(context):
    _page(context).select_language("English")


@then("the user validates that the courses and programs are displayed in English")
def verify_english_language(context):
    _page(context).verify_selected_language_content("English")


@then('user clicks on the "course preferences" dropdwon and selcts the second option from the dropdown list')
def select_second_course_preference(context):
    _page(context).change_course_preference_to_second_option()


@then('user click on the"level preferences" dropdown and selects the desired second level from the list')
def select_second_level_preference(context):
    _page(context).change_level_preference_to_second_option()


@then("user validates the respective courses and programs listed under the \"Programs & Courses recommended based on preferences\" section")
def verify_filtered_recommendations(context):
    _page(context).verify_recommended_items()


@then("user selects back the original course and level preferences to reset the filters")
def restore_preferences(context):
    _page(context).restore_original_preferences()


@then("user validates that the courses and programs are displayed based on the original preferences")
def verify_original_recommendations(context):
    _page(context).verify_preferences_applied()


@given("the user has successfully enrolled in a course")
def user_has_enrolled_in_course(context):
    _page(context).verify_course_details_and_modules()


@when('the user selects the "{program}" program from list and click on it')
def select_program(context, program):
    if program != "test-program testing1":
        raise ValueError(f"Unsupported program: {program}")
    _page(context).open_program()


@then('the user should be navigated to the "{program}" program details page and click on the "Enroll" button')
def enroll_in_program(context, program):
    if program != "test-program testing1":
        raise ValueError(f"Unsupported program: {program}")
    _page(context).enroll_in_program()


@when('user clicks on the "{label}" button in the confirm enrolment popup')
@then('user clicks on the "{label}" button in the confirm enrolment popup')
@when('then user clicks on the "{label}" button in the confirm enrolment popup')
@then('then user clicks on the "{label}" button in the confirm enrolment popup')
def confirm_program_enrollment(context, label):
    if label.casefold() != "confirm":
        raise ValueError(f"Unsupported enrollment confirmation button: {label}")
    _page(context).confirm_program_enrollment()


@when("user lands on the program overview tab/page and then user clicks on the program progress tab/page")
@then("user lands on the program overview tab/page and then user clicks on the program progress tab/page")
def open_program_progress(context):
    _page(context).open_program_progress()


@then("user validates the program progress details are displayed correctly")
def verify_program_progress(context):
    _page(context).verify_program_progress()


@then("uer scroll up the screen if required to see available open courses with enroll button in program progress tab/page")
@then("uer scroll up the screen if required to see available open courses with enroll now button in program progress tab/page")
def open_available_program_course(context):
    _page(context).scroll_to_program_courses()


@then('user clicks on the "{label}" button for the available first open course in the program progress tab/page')
def click_first_course_enroll(context, label):
    if label not in ("Enroll", "Enroll Now"):
        raise ValueError(f"Unsupported course button: {label}")
    _page(context).open_first_available_program_course()


@then('user lands on the course details page with "{label}" button and clicks on the "{label}" button')
def enroll_course_details(context, label):
    if label != "Enroll Now":
        raise ValueError(f"Unsupported course enrollment button: {label}")
    _page(context).click_course_enroll_now()


@when('user clicks on the "{label}" button on Start learning with your course popup')
@then('user clicks on the "{label}" button on Start learning with your course popup')
@when('then user clicks on the "{label}" button on Start learning with your course popup')
@then('then user clicks on the "{label}" button on Start learning with your course popup')
def enroll_course_popup(context, label):
    if label != "Enroll Now":
        raise ValueError(f"Unsupported course enrollment button: {label}")
    _page(context).confirm_start_learning_enrollment()


@then('the user should be able to see "{message}" message on the screen')
@then('user should be able to see "{message}" message on the screen')
def verify_enrollment_message(context, message):
    if message != "Successfully Enrolled!":
        raise ValueError(f"Unsupported enrollment message: {message}")
    _page(context).verify_course_enrollment_success()


@then("then user lands on the course details screen with all modules listed")
@given("then user lands on the course details screen with all modules listed")
def verify_course_modules(context):
    _page(context).verify_course_details_and_modules()


@then('user scroll down the left side panel and selects the "{module}" module and clicks on the module + icon')
def open_course_module(context, module):
    if module != "Try Activity Oct14":
        raise ValueError(f"Unsupported module: {module}")
    _page(context).open_self_serve_module()


@when("user clicks on the first lesson from the list")
@then("user clicks on the first lesson from the list")
@when("then user clicks on the first lesson from the list")
@then("then user clicks on the first lesson from the list")
def open_first_lesson(context):
    _page(context).open_first_lesson()


@then("user validates that the lesson content is displayed correctly")
def verify_lesson_content(context):
    _page(context).verify_lesson_content()


@then("user selects the first activity from the list to start learning and click on the strat button of first activity")
def start_first_activity(context):
    _page(context).start_first_activity()


@then('user validates the "{popup}" popup and clicks on the "{label}" button')
def confirm_certificate_popup(context, popup, label):
    if popup != "Review Your Certificate Name" or label != "Confirm & Continue":
        raise ValueError(f"Unsupported certificate confirmation: {popup}, {label}")
    _page(context).confirm_certificate_name()


@then("user clicks on the button of the first activity to start learning")
def click_activity_start(context):
    _page(context).start_activity()


@then("user validates that the first activity content is displayed correctly")
def verify_job_category_content(context):
    _page(context).verify_job_category_screen()


@then('user should validates the "{section}" section with jobs categories')
def verify_job_category_section(context, section):
    if section != "Choose your preferred job category":
        raise ValueError(f"Unsupported section: {section}")
    _page(context).verify_job_categories_and_random_role()


@then('user able to scroll up the screen and see 8 different job categories listed on the screen and "{label}" CTA button')
@then('then user able to scroll up the screen and see 8 different job categories listed on the screen and "{label}" CTA button')
def verify_job_categories_and_random_role(context, label):
    if label.casefold() != "select a random job role for me":
        raise ValueError(f"Unsupported job-role button: {label}")
    _page(context).verify_job_categories_and_random_role()


@when('user clicks on the "{label}" CTA button and validates the random job role is displayed correctly')
@then('user clicks on the "{label}" CTA button and validates the random job role is displayed correctly')
def select_random_job_role(context, label):
    if label.casefold() != "select a random job role for me":
        raise ValueError(f"Unsupported job-role button: {label}")
    _page(context).select_random_job_role()


# @then("user should be able to see the speaking person name and speaker icon in job role section")
# def verify_job_role_speaker(context):
#     _page(context).verify_job_role_and_speaker()
#
#
# @when("user clicks on the speaker icon in the job role section and validates that the audio is played correctly")
# @then("user clicks on the speaker icon in the job role section and validates that the audio is played correctly")
# def play_job_role_audio(context):
#     _page(context).play_job_role_audio()
#
#
# @then('user scroll down the screen to see "{section}" section and validates its content is displayed correctly')
# @then('user scroll down the screen to see the "{section}" section and validates its content is displayed correctly')
# def verify_scenario_section(context, section):
#     if section.casefold() == "this situation":
#         _page(context).verify_situation()
#     elif section.casefold() == "your goal":
#         _page(context).verify_goal()
#     else:
#         raise ValueError(f"Unsupported scenario section: {section}")
#
#
# @when('user clicks on the speaker icon in the "{section}" section and validates that the audio is played correctly')
# @then('user clicks on the speaker icon in the "{section}" section and validates that the audio is played correctly')
# def play_scenario_section_audio(context, section):
#     if section.casefold() == "this situation":
#         _page(context).play_situation_audio()
#     elif section.casefold() == "your goal":
#         _page(context).play_goal_audio()
#     else:
#         raise ValueError(f"Unsupported scenario section: {section}")


@then('user scroll down the screen to see the "{label}" CTA button if scrolling is required and clicks on the "{label}" button')
def begin_conversation(context, label):
    if label.casefold() != "begin conversation":
        raise ValueError(f"Unsupported conversation button: {label}")
    _page(context).begin_conversation()


@then("user validates that the conversation interface is displayed correctly")
def verify_conversation_interface(context):
    _page(context).verify_conversation_interface()


@given('the user has clicked on the "{label}" button')
def user_has_clicked_begin_conversation(context, label):
    if label.casefold() != "begin conversation":
        raise ValueError(f"Unsupported button: {label}")
    _page(context).verify_conversation_interface()


# @then('user should see scenario title and "this situation" and "your goal" sections in the left panel of the conversation interface with down dropdowns')
# def verify_conversation_sidebar(context):
#     _page(context).verify_conversation_sidebar()
#
#
# @when('user clicks on the down dropdown of "{section}" section and validates its content is displayed correctly')
# @then('user clicks on the down dropdown of "{section}" section and validates its content is displayed correctly')
# def toggle_conversation_section(context, section):
#     _page(context).toggle_conversation_section(section)


@then("user should see the conversation messages area in the right panel of the conversation interface")
def verify_conversation_messages(context):
    _page(context).verify_conversation_messages()


@then("user should be able to see the speaker name with his/her designation and speaker iocn")
@then("user should be able to see the speaker name with his/her designation and speaker icon")
def verify_conversation_speaker(context):
    _page(context).verify_conversation_speaker()


@when("user clicks on the speaker icon and validates that the audio is played with correct voice. If the speaker name is female, the voice should be female, and if the speaker name is male, the voice should be male.")
@then("user clicks on the speaker icon and validates that the audio is played with correct voice. If the speaker name is female, the voice should be female, and if the speaker name is male, the voice should be male.")
def play_conversation_speaker_audio(context):
    _page(context).play_conversation_speaker_audio()


@then('user scroll down the conversation section using scrollbar and should see the input area to type messages in the conversation interface and recording mic icon and send button with "{count:d} inputs left" helping text')
def verify_conversation_input_controls(context, count):
    _page(context).verify_input_controls()
    _page(context).verify_inputs_left(count)


@when('user should be able to click on the input area and type a message timed in this order "{message1}", "{message2}", "{message3}", "{message4}", "{message5}" in the input area and send it successfully')
@then('user should be able to click on the input area and type a message timed in this order "{message1}", "{message2}", "{message3}", "{message4}", "{message5}" in the input area and send it successfully')
@when('user should be able to type a message  timed in this order "{message1}", "{message2}", "{message3}", "{message4}", "{message5}" in the input area and send it successfully')
@then('user should be able to type a message  timed in this order "{message1}", "{message2}", "{message3}", "{message4}", "{message5}" in the input area and send it successfully')
def send_conversation_messages(context, message1, message2, message3, message4, message5):
    expected_messages = ("Testing1", "Testing2", "Testing3", "Testing4", "Testing5")
    if (message1, message2, message3, message4, message5) != expected_messages:
        raise ValueError(f"Unexpected conversation messages: {expected_messages}")
    _page(context).send_five_messages()


@when("user should wait for the responsive next question after sending each message")
@then("user should wait for the responsive next question after sending each message")
@when("then user should wait for the responsive next question after sending each message")
@then("then user should wait for the responsive next question after sending each message")
def wait_for_next_question(context):
    _page(context).wait_for_next_question()


@then("user should be able to see the sent messages following with next question after sending each message")
def verify_sent_messages_and_responses(context):
    _page(context).verify_sent_messages_and_responses()


@then("user should see the speaker name with his/her designation and speaker icon for each responsive question")
def verify_response_speakers(context):
    _page(context).verify_response_speaker()


@when("user should see the audio played with correct voice for each responsive question when clicking on the speaker icon")
@then("user should see the audio played with correct voice for each responsive question when clicking on the speaker icon")
def play_response_audio(context):
    _page(context).play_response_audio()


@then('user should see the "{count:d} inputs left" helping text updated correctly after sending each message')
def verify_remaining_inputs(context, count):
    _page(context).verify_inputs_left(count)


@then('user should see the "{count:d} inputs left" helping text updated correctly after sending the first message')
def verify_remaining_after_first_message(context, count):
    _page(context).verify_inputs_left(count)


@then('user should see the "{count:d} inputs left" helping text updated correctly after sending the second message')
def verify_remaining_after_second_message(context, count):
    _page(context).verify_inputs_left(count)


@then('user should see the "{count:d} inputs left" helping text updated correctly after sending the third message')
def verify_remaining_after_third_message(context, count):
    _page(context).verify_inputs_left(count)


@then('user should see the "{count:d} input left" helping text updated correctly after sending the fourth message')
def verify_remaining_after_fourth_message(context, count):
    _page(context).verify_inputs_left(count)


@then('after submitting last message, screen will get load with "{submitted}"message and then "{analysing}" message then score screen will appear')
@then('then after submitting last message, screen will get load with "{submitted}"message and then "{analysing}" message then score screen will appear')
def verify_response_submitted(context, submitted, analysing):
    if submitted.casefold() != "your response submitted...." or analysing.casefold() != "analysing your answer...":
        raise ValueError("Unexpected response submission status text")
    _page(context).verify_response_submission_and_score()


@then("user should see the score screen displayed correctly with the evaluated score and feedback for the submitted responses")
def verify_score_screen_with_feedback(context):
    _page(context).verify_score_screen()


@given("user on the score screen")
def user_is_on_score_screen(context):
    _page(context).verify_score_screen()


@then("user should see the score with round circle,scoring keywith dropdown and on clicking on the dropdown, the detailed scoring criteria should be displayed correctly")
def verify_score_and_scoring_criteria(context):
    _page(context).open_scoring_key()


@then('user should see the "View chat" CTA button and on clicking on the "View chat" button')
def click_view_chat(context):
    _page(context).open_view_chat()


@then('user should be able to view the chat conversation correctly and then close the chat view successfully on clicking the "View chat"close icon')
def close_view_chat(context):
    _page(context).close_view_chat()


@when('user should see the "View chat" CTA button and on clicking it, the user should be able to view the chat conversation correctly and then close the chat view successfully on clicking the close icon')
@then('user should see the "View chat" CTA button and on clicking it, the user should be able to view the chat conversation correctly and then close the chat view successfully on clicking the close icon')
def view_and_close_chat(context):
    _page(context).view_and_close_chat()


@then('user should see the "Try again" CTA button and "Try new scenario" CTA button')
def verify_try_again_and_new_scenario(context):
    _page(context).verify_try_again_and_new_scenario_buttons()


@when('then user clicks on the "Try new scenario" CTA button, the user should be able to navigates to the choose your preferred scenario page successfully')
@then('then user clicks on the "Try new scenario" CTA button, the user should be able to navigates to the choose your preferred scenario page successfully')
@when('on clicking the "Try new scenario" CTA button, the user should be able to navigates to the choose your preferred scenario page successfully')
@then('on clicking the "Try new scenario" CTA button, the user should be able to navigates to the choose your preferred scenario page successfully')
def open_try_new_scenario(context):
    _page(context).open_try_new_scenario()


@then('user should see the "Try new scenario" CTA button')
def verify_try_new_scenario_button(context):
    _page(context).verify_try_new_scenario_button()


@when('user select and clicks on the "{category}" job category from the list')
@then('user select and clicks on the "{category}" job category from the list')
@when('user selects the "{category}" job category from the list')
@then('user selects the "{category}" job category from the list')
def select_job_category(context, category):
    if category != "Beauty and Wellness":
        raise ValueError(f"Unsupported job category: {category}")
    _page(context).select_beauty_and_wellness()


@then("user should be able to see the \"Creating your scenario\" loading screen for few seconds")
def verify_scenario_loading(context):
    _page(context).verify_scenario_loading()


@then("user should be navigated to the Begin conversation interface for the selected job category - job role(your role) & scenario details")
def verify_selected_scenario(context):
    _page(context).verify_selected_scenario()


@then('user should be able to see the role from this list "("Assistant Beauty Therapist" , "Nail Technician" , "Manager ‚Äì Beauty and Wellness Centre" , "Hairdresser and Stylist", "Spa Assistant")"')
def verify_beauty_wellness_role(context):
    _page(context).verify_selected_scenario()


@then('user should be able to see the "Try again" CTA button')
@then('user should see the "Try again" CTA button')
def verify_try_again_button(context):
    _page(context).verify_try_again_button()


@when('then user clicks onthe "Try again" CTA button, the user should be able to restart the conversation successfully and repeat the same 5 inputs submission steps')
@then('then user clicks onthe "Try again" CTA button, the user should be able to restart the conversation successfully and repeat the same 5 inputs submission steps')
@when('then user clicks on the "Try again" CTA button, the user should be able to restart the conversation successfully and repeat the same 5 inputs submission steps')
@then('then user clicks on the "Try again" CTA button, the user should be able to restart the conversation successfully and repeat the same 5 inputs submission steps')
@when('on clicking the "Try again" CTA button, the user should be able to restart the conversation successfully and repeat the same 5 inputs submission steps')
@then('on clicking the "Try again" CTA button, the user should be able to restart the conversation successfully and repeat the same 5 inputs submission steps')
def try_again_and_repeat_conversation(context):
    _page(context).click_try_again_and_resubmit()


@given('then user clicks on the "Try again" CTA button, the user should be able to navigates to the conversation interface successfully')
@when('then user clicks on the "Try again" CTA button, the user should be able to navigates to the conversation interface successfully')
@then('then user clicks on the "Try again" CTA button, the user should be able to navigates to the conversation interface successfully')
def try_again_to_conversation(context):
    _page(context).click_try_again_to_conversation()


@then("user should be able to see the score screen after submitting the repeated 5 inputs successfully")
def verify_repeated_submission_score(context):
    _page(context).verify_score_screen()
