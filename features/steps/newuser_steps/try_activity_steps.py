"""Steps for features/newuser.feature > the @TRY_Activity scenarios
("Dev Try Activity - Self Serve" course).

Run the WHOLE @TRY_Activity set in order, e.g.
`behave features/newuser.feature --tags=@TRY_Activity`. The first scenario
registers a brand-new account (email and OTP typed in by hand) and every later
scenario continues as that user on the same page, so a scenario run on its own
has nothing to continue from.

Only wordings unique to the Try scenarios are defined here. The ones they share
with the other course scenarios in the same feature - clicking a button,
option or course, "the user should be able to see the ...", "the user should
be navigated to the ... page", the enrollment and certificate popups - already
have a definition in business_planner_steps.py or newuser_steps.py, and
behave's step registry is global, so a second definition would be an
AmbiguousStep error. Those single definitions route to TryActivityPage while
the running scenario is tagged @TRY_Activity (TryActivityPage.owns()).

The step texts keep the feature file's own spelling (sceond, thumps, wiat,
resposne ...) because behave matches them literally.
"""

from behave import then, when

from pages.Newuser.try_activity_page import TryActivityPage
from utils.helpers import attach_screenshot


def _page(context):
    """Reuse one TryActivityPage for the whole feature.

    The object tracks state across steps and scenarios (the course URL, the
    activity iframe, which activity is running, whether the certificate modal
    appeared) and behave discards context attributes at the end of a
    scenario, so the instance is held on the class and reset per feature by
    environment.py's before_feature.
    """
    TryActivityPage.owns(context)
    context.try_activity_page = TryActivityPage.for_page(context.page)
    return context.try_activity_page


# ---------- home / enrollment ----------

@then('the user scroll down the screen and user should be able to see the "{section}" section')
def scroll_to_section(context, section):
    _page(context).scroll_to_section(section)


@then('the user should be successfully enrolled in the "{course_name}" course')
def verify_enrolled_in_course(context, course_name):
    _page(context).verify_enrolled()


# ---------- Programs & Courses ----------

@when('the user lands on the "{label}" option')
def land_on_programs_and_courses(context, label):
    _page(context).open_programs_and_courses(label)


@then('user should be abl eto see the personalised preference popup and user clicks on the personalised preference close icon')
def close_personalised_preference_popup(context):
    _page(context).close_personalised_preference_popup()


@then('user lands on the "{label}" option')
def verify_on_programs_and_courses(context, label):
    _page(context).open_programs_and_courses(label)


@then('the user scroll down the page and should be navigated to the {section} section')
def scroll_to_named_section(context, section):
    _page(context).scroll_to_section_by_name(section)


@then('the user scroll down the page and should be navigated to the {destination} page')
def scroll_to_courses(context, destination):
    _page(context).scroll_to_courses(destination)


# ---------- certificate profile name popup ----------

@then('the certificate profile name confirmation popup should be displayed')
def verify_certificate_profile_popup(context):
    _page(context).verify_certificate_popup()


@then('user lands on the course content screen')
def confirm_certificate_and_open_activity(context):
    _page(context).confirm_certificate_and_open_activity()


@then('user lands on the course content screen and click on the "{activity}" activity "{button}" button again')
def confirm_certificate_and_restart(context, activity, button):
    _page(context).confirm_certificate_and_restart(activity, button.lower())


@then('user lands on the "{activity}" activity content screen')
def land_on_activity_content(context, activity):
    _page(context).land_on_activity_content(activity)


# ---------- course page activities ----------

@when('the user clicks on the "{activity}" activity')
def click_activity(context, activity):
    _page(context).click_activity(activity)


@when('the user lands on the "{activity}" activity')
def land_on_activity(context, activity):
    _page(context).land_on_activity(activity)


@then('user navigates back to the "{activity}" activity page and click on the "{resume_activity}" resume button')
def resume_activity(context, activity, resume_activity):
    _page(context).resume_activity(activity, resume_activity)


@then('user will move to the "{activity}" activity page')
def verify_moved_to_activity(context, activity):
    _page(context).verify_on_activity(activity)


@then('the user should be navigated to the "{activity}" activity page and see the details')
def verify_activity_details(context, activity):
    _page(context).verify_on_activity(activity)


@then('user clicks on the next activity arrow button and navigates to the next activity content page')
def go_to_next_activity_content(context):
    _page(context).go_to_next_activity()


@when('the user clicks on the next activity arrow button')
@then('user clicks on the next activity arrow button')
def click_next_activity_arrow(context):
    _page(context).go_to_next_activity()


@then('user should be able to see the completed status for all {count:d} activities with green color tick mark')
def verify_all_activities_completed(context, count):
    _page(context).verify_all_activities_completed(count)


# ---------- DEV :: Try Activity 1 - job role + prompt ----------

@then('the user should be navigated to the "{activity}" activity and clicks on the "{button}" button')
def open_activity_and_click(context, activity, button):
    _page(context).open_activity_and_click(activity, button)


@then('user should be able to see the "{first}" option and "{second}" option and user should be able to select any of the options')
def verify_job_role_options(context, first, second):
    _page(context).verify_job_role_options(first, second)


# The "Let me enter my job role" variant (double quotes) is matched by
# student_HPS_steps.py's 'user clicks on the "{button}" button', which routes
# to TryActivityPage.click_button for @TRY_Activity scenarios.
@then('user clicks on the \'{option}\' option and clicks on the "{button}" button')
def choose_job_role_option_and_click(context, option, button):
    page = _page(context)
    page.choose_job_role(option)
    page.click_activity_button(button)


@then('user clicks on the choose a job role input field and enters the "{job_role}" job role and clicks on the submit button')
def enter_job_role(context, job_role):
    _page(context).enter_job_role(job_role)


@then('user clicks on the try writing a prompt input field and enters the "{prompt}" and clicks on the submit button')
@then('user clicks on the try writing a prompt input field and enters this "{prompt}" and clicks on the submit button')
def enter_prompt_and_submit(context, prompt):
    _page(context).enter_prompt_and_submit(prompt)


@then('wait for the response and user should be able to see the Feedback screen with the "{button}" button')
def wait_for_feedback_screen(context, button):
    _page(context).wait_for_feedback_with(button)


@when('the user clicks on the "{button}" button and then clicks on the try activity back arrow button')
def try_again_then_back(context, button):
    _page(context).try_again_then_back(button)


# ---------- DEV :: Try Activity 2 - AI audio ----------

@then('user see the "{heading}" page and with {count:d} radio button options')
def verify_heading_and_radio_options(context, heading, count):
    _page(context).verify_heading_and_radio_options(heading, count)


@then('user clicks on the sceond radio button option and clicks on the "{button}" button')
def select_second_option_and_continue(context, button):
    _page(context).select_second_option_and_continue(button)


@then('then user lands on the select audio voice screen with {count:d} audio options')
def verify_voice_options(context, count):
    _page(context).verify_voice_options(count)


@then('user selects third audio option and clicks on the "{button}" button')
def select_third_voice_and_submit(context, button):
    _page(context).select_third_voice_and_submit(button)


@then('wait for the feedback and validates the feedback section')
def wait_for_feedback_section(context):
    _page(context).wait_for_feedback_section()


@then('user should be able to see the "{button}" button')
def verify_activity_button(context, button):
    _page(context).verify_activity_button(button)


@when('the user clicks on the "{button}" button and wait for the response and user should be able to see the generated audio section with play icon')
def generate_audio(context, button):
    _page(context).generate_audio(button)


@when('the user clicks on the play icon and listens to the generated audio')
def play_generated_audio(context):
    _page(context).play_generated_audio()


@then('user should be able to see the 2 option like one with thumps up option and another one with tmups down option')
def verify_rating_options(context):
    _page(context).verify_rating_options()


@then('user clicks on the thumps up option and wait for the response')
def click_thumbs_up(context):
    _page(context).click_thumbs_up()


@then('then user will receive the Message popup with Tick mark and "{button}" button')
def verify_completion_popup(context, button):
    _page(context).verify_completion_popup(button)


@then('User should clicks on the "{button}" button')
def click_finish(context, button):
    _page(context).click_finish(button)
    attach_screenshot(context.page, f"Clicked the '{button}' button")


# ---------- DEV :: Try Activity 3 - AI image prompt ----------

@then('user should be able to see the "{section}" section with input field')
def verify_generate_image_section(context, section):
    _page(context).verify_generate_image_section(section)


@then('user clicks on the generate image input field and enters this "{prompt}"')
def enter_image_prompt(context, prompt):
    _page(context).enter_image_prompt(prompt)


@then('then clicks on the "{button}" button and wiat for the resposne')
def evaluate_prompt(context, button):
    _page(context).evaluate_prompt(button)


@then('user will get the feedback screen and clicks on the Try activity back arrow button and navigates back to the course content page')
def back_to_course_from_feedback(context):
    _page(context).back_to_course_from_feedback()
