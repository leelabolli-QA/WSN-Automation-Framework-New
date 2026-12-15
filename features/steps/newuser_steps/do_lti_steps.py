"""Steps for features/newuser.feature > the @DO_Lti scenarios ("Do- LTI_ QA"
course).

Run the WHOLE @DO_Lti set in order, e.g.
`behave features/newuser.feature --tags=@DO_Lti`. The first scenario registers
a brand-new account (email and OTP typed in by hand) and every later scenario
continues as that user on the same page, so a scenario run on its own has
nothing to continue from.

Only wordings unique to the Do-LTI scenarios are defined here. The ones they
share with the other course scenarios in the same feature - clicking a button
or course, "the user should be able to see the ...", "the user should be
navigated to the ... page", the enrollment and certificate popups - already
have a definition in business_planner_steps.py, newuser_steps.py or
try_activity_steps.py, and behave's step registry is global, so a second
definition would be an AmbiguousStep error. The shared definitions route to
DoLtiPage while the running scenario is tagged @DO_Lti (DoLtiPage.is_active()).

Lines 532-536 of the feature are "And" steps after a "When", which behave
treats as When steps, so their "should be able to see/click" wordings are
registered as @when here as well.
"""

import parse
from behave import register_type, then, when

from pages.Newuser.do_lti_page import DoLtiPage


def _page(context):
    """Reuse one DoLtiPage for the whole feature.

    The object tracks state across steps and scenarios (the course URL, the
    activity iframe, which question is on screen, whether it was submitted)
    and behave discards context attributes at the end of a scenario, so the
    instance is held on the class.
    """
    DoLtiPage.owns(context)
    context.do_lti_page = DoLtiPage.for_page(context.page)
    return context.do_lti_page


# ---------- course page ----------

@then('the user clicks on the "{lesson}" dropdown and expands the lesson')
def expand_lesson(context, lesson):
    _page(context).expand_lesson(lesson)


# ---------- certificate profile name popup ----------
#
# Pinned to "DO-LTI-N": the Try step with the same wording expects a Try
# activity name. This file loads first, so these lines reach this definition.

@then('user lands on the course content screen and click on the "DO-LTI-{number:d}" activity "{button}" button again')
def confirm_certificate_and_restart(context, number, button):
    _page(context).confirm_certificate_and_restart(f"Do-LTI-{number}", button.lower())


# ---------- opening an activity ----------

@when('the user navigated to the Do-LTI-{number:d} activity page')
def land_on_do_activity(context, number):
    _page(context).land_on_do_activity(f"Do-LTI-{number}")


@when('the user should be able to see the Do-LTI-{number:d} activity content')
def verify_activity_content(context, number):
    _page(context).verify_visible(f"Do-LTI-{number} activity content")


@when('the user should be able to see the Do-LTI-{number:d} activity video/session')
def verify_activity_video(context, number):
    _page(context).verify_visible(f"Do-LTI-{number} activity video/session")


@when('the user should be able to see the video controls')
def verify_video_controls(context):
    _page(context).verify_visible("video controls")


@when('the user should be able to see the "Play the scenario" button')
def verify_play_the_scenario_button(context):
    _page(context).verify_visible('"Play the scenario" button')


@when('the user should be able to click on the "{button}" button')
@then('the user should be able to click on the "{button}" button')
def verify_can_click(context, button):
    _page(context).verify_can_click(button)


# ---------- the session video ----------

@then('the session/video should start playing')
def verify_session_playing(context):
    _page(context).verify_session_playing()


@then('the user should be able to watch the session until completion')
def watch_session_until_complete(context):
    _page(context).watch_session_until_complete()


# ---------- the questions ----------

@then('the user should be navigated to the Do Activity questions with speaker icons')
@then('the user should be navigated to the next activity question screen with speaker icons for each question')
def verify_question_screen(context):
    _page(context).verify_question_screen()


@then('then user clicks on the all speaker icons and listens to the audio for all of them')
def play_all_speakers(context):
    _page(context).play_all_speakers()


@then('the user should be able to select and clicks on the {ordinal} answer radio button')
@then('the user should be able to select and clicks on the {ordinal} option radio button')
def select_radio_option(context, ordinal):
    _page(context).select_options("radio", [ordinal])


@then('the user should be able to select and clicks on the {first} and {second} option checkboxes')
def select_checkbox_options(context, first, second):
    _page(context).select_options("checkbox", [first, second])


# student_B2C_try_selfserve_steps.py defines 'user should be able to see the
# "Try again" CTA button' and behave matches step text case-insensitively, so
# that B2C step would catch the Do-LTI line too. The DoLtiTryAgain type matches
# "Try Again" with this exact capitalisation only: the Do-LTI line comes here,
# the B2C wording ("Try again") stays with the B2C step, and the two patterns
# do not collide (no AmbiguousStep).
@parse.with_pattern(r"(?-i:Try Again)")
def _parse_do_lti_try_again(text):
    return text


register_type(DoLtiTryAgain=_parse_do_lti_try_again)


@then('user should be able to see the "{label:DoLtiTryAgain}" CTA button')
def verify_try_again_cta(context, label):
    _page(context).verify_try_again_visible()


@then('the user should be able to scroll up the screen inside iframe and see the "Submit" button completely')
def scroll_to_submit(context):
    _page(context).scroll_to_submit()


@then('then user clicks on the submit button and wait for the response')
def submit_and_wait(context):
    _page(context).submit_answer()


@then('the user should be able to click on the "{button}" button and wait for the response')
def click_and_wait_for_response(context, button):
    page = _page(context)
    if button.strip().lower() == "submit":
        page.submit_answer()
    else:
        page.click_button(button)


@then('the answer should be submitted successfully')
def verify_answer_submitted(context):
    _page(context).verify_answer_submitted()


# ---------- the result screen ----------

@then('the user should be navigated to the Do Activity all {count:d} questions completion screen')
def verify_completion_screen(context, count):
    _page(context).verify_completion_screen(count)


@then('the user should be able to see that all {count:d} questions are completed')
def verify_all_questions_completed(context, count):
    _page(context).verify_all_questions_completed(count)


@then('then user validates the activity1 card , activity2 card and activity3 card')
def validate_activity_cards(context):
    _page(context).validate_activity_cards()


@then('the user should be navigated to the next step/activity')
def verify_moved_to_next_step(context):
    _page(context).verify_moved_to_next_step()
