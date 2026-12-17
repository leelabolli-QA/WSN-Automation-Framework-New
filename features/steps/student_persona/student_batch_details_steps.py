"""Steps for features/student.feature > "Batch Details validation".

The In Progress / Completed tab steps are shared with the Programs & Courses
scenario and live in programs_courses_steps.py. Step texts keep the feature
file's own wording ("scrolldown", "and and") because behave matches them
literally.
"""

from behave import given, then

from pages.student_persona.batch_details_page import StudentBatchDetailsPage
from utils.helpers import attach_screenshot


def _page(context):
    return StudentBatchDetailsPage(context.page)


@given("user is on Programs & Courses page")
def on_programs_and_courses(context):
    _page(context).ensure_programs_and_courses()
    attach_screenshot(context.page, "Programs & Courses page")


@then('user clicks on "{course}" course card and navigates to the respective course details card')
def open_course(context, course):
    _page(context).open_course(course)
    attach_screenshot(context.page, f"Opened {course} course details")


@then('user go and clicks on the "View Batch" button and navigates to the batch details screen')
def open_view_batch(context):
    _page(context).open_view_batch()
    attach_screenshot(context.page, "Batch details screen")


@then("user validates the batch name and course name")
def validate_batch_and_course_name(context):
    _page(context).validate_batch_and_course_name()
    attach_screenshot(context.page, "Validated batch name and course name")


@then("user validates the course timeline section")
def validate_course_timeline(context):
    _page(context).validate_course_timeline()
    attach_screenshot(context.page, "Validated course timeline")


@then("user clicks on the genral info tab and validates the general info tab")
@then("user validates the general info tab")
def validate_general_info(context):
    _page(context).validate_general_info()
    attach_screenshot(context.page, "Validated General Info tab")


@then("user validates the batch activity section and and clicks on the Announcements chat icon and user shouldn't see chat input field at bottom")
def open_announcements_chat(context):
    _page(context).open_announcements_chat_and_validate_read_only()
    attach_screenshot(context.page, "Announcements chat without input field")


@then("user clicks on the browser back button and lands on the batch details screen")
@then("user clicks on the browser back button and navigates to the batch details screen")
@then("clicks on the browser back button and lands on the batch details screen")
def back_to_batch_details(context):
    _page(context).back_to_batch_details()
    attach_screenshot(context.page, "Back on batch details screen")


@then("scrolldown the screen and go to the activity section and then clicks on the Community chat icon")
def open_community_chat(context):
    _page(context).open_community_chat()
    attach_screenshot(context.page, "Opened Community chat")


@then('clicks on the chat input field and enter "{message}" and then clicks on the send icon')
def send_chat_message(context, message):
    _page(context).send_chat_message(message)
    attach_screenshot(context.page, f"Sent chat message: {message}")


@then("user scrolldown the screen")
def scroll_down(context):
    _page(context).scroll_down()
    attach_screenshot(context.page, "Scrolled down batch details")


@then("user validates the Batch Regional Manager section and clicks on the first Regional Manager chat icon and then wait to load chat screen")
def open_regional_manager_chat(context):
    _page(context).open_first_regional_manager_chat()
    attach_screenshot(context.page, "Opened Regional Manager chat")


@then("user validates the Batch Faculty section and clicks on the first faculty chat icon and then wait to load chat screen")
def open_faculty_chat(context):
    _page(context).open_first_faculty_chat()
    attach_screenshot(context.page, "Opened Faculty chat")


@then('scroll down the screen and go to the "Upcoming Activities" section')
def validate_upcoming_activities(context):
    _page(context).validate_upcoming_activities()
    attach_screenshot(context.page, "Validated Upcoming Activities section")


@then("user go up and clicks on the Batch members tab and clicks on the Batch members tab")
def open_batch_members(context):
    _page(context).open_batch_members()
    attach_screenshot(context.page, "Opened Batch Members tab")


@then("user clciks on the first student card and validates the respective user profile details")
def open_first_student_profile(context):
    _page(context).open_first_student_profile()
    attach_screenshot(context.page, "Opened first student profile")


@then("user goes to the profile information section and clicks on the chat icon")
def open_profile_chat(context):
    _page(context).open_profile_chat()
    attach_screenshot(context.page, "Opened chat from the student profile")


@then('user clicks on the input field and enters "{message}" and clicks on the send button')
def send_profile_chat_message(context, message):
    _page(context).send_chat_message(message)
    attach_screenshot(context.page, f"Sent chat message: {message}")
