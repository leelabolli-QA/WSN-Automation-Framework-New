"""Steps for features/newuser.feature > the @Collaborate_Lti scenarios
("Collaborate with Assessments" course).

Run the WHOLE @Collaborate_Lti set in order, e.g.
`behave features/newuser.feature --tags=@Collaborate_Lti`. The first scenario
registers a brand-new account (email and OTP typed in by hand) and every later
scenario continues as that user on the same page, so a scenario run on its own
has nothing to continue from.

Only wordings unique to the Collaborate scenarios are defined here. The ones
they share with the other course scenarios - registration, joining a batch,
the Programs & Courses screen, the certificate popup, "the user should be able
to see the ..." - already have a definition in newuser_steps.py,
student_HPS_steps.py, try_activity_steps.py or business_planner_steps.py, and
behave's step registry is global, so a second definition would be an
AmbiguousStep error.

The step texts keep the feature file's own spelling (abl eto, lsistens, ge,
the trailing backslash ...) because behave matches them literally.
"""

from behave import then, when

from pages.Newuser.collaborate_lti_page import CollaborateLtiPage, L


def _page(context):
    """Reuse one CollaborateLtiPage for the whole feature.

    The object tracks state across steps and scenarios (the course URL, the
    activity frame, which activity is open, the certificate modal) and behave
    discards context attributes at the end of a scenario, so the instance is
    held on the class.
    """
    CollaborateLtiPage.owns(context)
    context.collaborate_lti_page = CollaborateLtiPage.for_page(context.page)
    return context.collaborate_lti_page


# ---------- home / Programs & Courses ----------

@then('user will lands on the home screen')
def verify_on_home_screen(context):
    _page(context).verify_on_home_screen()


@when('the user clicks and lands on the "{label}" option')
def open_programs_and_courses(context, label):
    _page(context).open_programs_and_courses_and_close_popup(label)


@then('user go to "{section}" courses section and click on the ""{course}" course card')
def open_course_from_section(context, section, course):
    _page(context).open_course_from_section(section, course)


# ---------- course content page / vocational popup ----------

@when('the user navigates to the course content page')
def navigate_to_course_content(context):
    _page(context).navigate_to_course_content()


@then('user should be able to see the "{name}" popup')
@then('user should be able to see the "{name}" popup on clicking on "i" icon')
def verify_popup(context, name):
    _page(context).verify_popup(name)


@then('user be able to see the Trade/Vocational course dynamic dropdown with input field')
def verify_vocational_dropdown(context):
    _page(context).verify_vocational_dropdown()


@then('user clicks on the vocational input field and enters the "{text}" text and see the suggested list')
def search_vocational_course(context, text):
    _page(context).search_vocational_course(text)


@then('user selects the first option from the suggested list')
def select_first_vocational_option(context):
    _page(context).select_first_vocational_option()


@then('user clicks on the months dropdown and selects the first month from the list')
def select_first_month(context):
    _page(context).select_first_completion_option("month")


@then('user clicks on the year dropdown and selects the first year from the list')
def select_first_year(context):
    _page(context).select_first_completion_option("year")


# ---------- course overview ----------

@then('user should be able to see "i" icon next to the course name and clicks on the "i" icon')
def open_info_icon(context):
    _page(context).open_info_icon()


@then('on "{popup}" popup , user should be able to see the course description , course image, '
      'course duration , course language, course lessons , course assessments and validate all of these')
def verify_overview_details(context, popup):
    _page(context).verify_overview_details()


@then('then user clicks on the "{popup}" popup close icon')
def close_overview_popup(context, popup):
    _page(context).close_overview_popup()


@then('user should be able to see the "{section}" section and validates this section')
def verify_course_section(context, section):
    _page(context).verify_course_section(section)


@then('user should be able to see the "{name}" module with expand mode and validates it')
def verify_module(context, name):
    _page(context).verify_module(name)


@then('then user should be able to see the "{name}" lesson and validates it')
def verify_lesson(context, name):
    _page(context).verify_lesson(name)


@then('then user user able to see the "{name}" activity with start button')
def verify_activity_with_start(context, name):
    _page(context).verify_activity_with_start(name)


@then('user clicks on the collaborate start button')
def click_start(context):
    _page(context).start_collaborate_activity()


# ---------- starting the activity / certificate name popup ----------

@when('the user clicks on the "{activity}" start button')
@when('the user click on the "{activity}" start button')
def start_activity(context, activity):
    _page(context).start_collaborate_activity()


@then('user lands on the course content screen and click on the "{activity}" start button again')
@then('user lands on the course content screen and click on the collaborate start button again')
def confirm_certificate_and_start_again(context, activity="collaborate activity"):
    _page(context).confirm_certificate_and_start_again()


# ---------- the Collaborate activities screen ----------

@then('user lands on the collaborate activity content screen with start button')
def verify_activity_start_screen(context):
    _page(context).verify_activity_start_screen()


@then('user should be able collaborate activity start button and clicks on the collaborate second start button')
def click_second_start(context):
    _page(context).click_second_start()


@then('user able to see the collaborate activities screen with Pair Activity card , Group Role Play card , '
      'Group Case Study cards and validates all of them')
def verify_activities_screen(context):
    _page(context).verify_activities_screen()


@then('user clicks on the {card} card - view activity arrow and waits for the screen to load')
@then('user user clicks on the {card} card - view activity arrow and wait for the screen to load')
def open_activity_card(context, card):
    _page(context).open_activity_card(card)


@when('the user lands on the {activity} content section')
def land_on_activity_content(context, activity):
    _page(context).land_on_activity_content(activity)


@then('user lands on the collaborate activities screen')
def verify_on_activities_screen(context):
    _page(context).verify_on_activities_screen()


@then('user clicks on the Collaborate Activities back arrow button')
def back_to_activities(context):
    _page(context).back_to_activities()


@then('user clicks on the collaborate back arrow button and lands on the course content screen')
def back_to_course_content(context):
    _page(context).back_to_course_content()


# ---------- inside an activity ----------

@then('user able to see the "{section}" sections and validates the section')
@then('user see the "{section}" section and validates the section')
def verify_section(context, section):
    _page(context).verify_section(section)


@then('user scrolldown the iframe screen and see the "{section}" section and validates the section')
def scroll_and_verify_section(context, section):
    _page(context).verify_section(section, scroll=True)


@then('user see and clicks on the "{section}" speaker icon and listens to the audio')
@then('user see and clicks on the "{section}" speaker icon and lsistens to the audio')
@then('user see and clicks on the "{section}" speaker icon and listens to the audio\\')
def play_section_speaker(context, section):
    _page(context).play_section_speaker(section)


@then('clicks on the "{label}" card and wait for the response')
def click_reflect(context, label):
    _page(context).click_reflect(label)


@then('user should be able to see the lesson-concepts chip card and user clicks on the third chip card')
def click_third_lesson_chip(context):
    _page(context).click_chip(L.LESSON_THIRD_CHIP_CARD, "the third lesson-concepts chip card")


@then('user should be able to see the role-play chip card and user clicks on the first chip card')
def click_first_role_play_chip(context):
    _page(context).click_chip(L.ROLEPLAY_FIRST_CHIP_CARD, "the first role-play chip card")


@then('user should get the concept chips and clicks on the first concept chip card')
def click_first_concept_chip(context):
    _page(context).click_chip(L.CONCEPT_FIRST_CHIP_CARD, "the first concept chip card")


@then('user will get the student number chips card and user should click on the third student number chip card')
def click_third_student_chip(context):
    _page(context).click_chip(L.STUDENT_THIRD_CHIP_CARD, "the third student number chip card")


@then('user will get the opened ended question with input field')
@then('wait for the question load with input field')
def verify_question_input(context):
    _page(context).verify_question_input()


@then('user clicks on the input field and enter this "{text}" and clicks on the submit button')
@then('user clicks on the concept input field and enters this "{text}" and clicks on the submit button')
def send_answer(context, text):
    _page(context).send_answer(text)


@then('user will get questions with input field and user clicks on the input field and enters this "{text}" '
      'and clicks on the submit button and repeat this until we ge the feedback screen')
def answer_until_feedback(context, text):
    _page(context).answer_until_feedback(text)


@then('wait for the response and see the score and feedback section')
@then('user able to see the score and feedback section')
def verify_feedback(context):
    _page(context).verify_feedback()
