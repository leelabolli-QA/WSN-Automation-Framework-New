from behave import given, then, when

from pages.Newuser.student_ai_plan_builder_page import StudentAIPlanBuilderPage
from utils.helpers import attach_screenshot


def _page(context):
    page = getattr(context, "student_ai_plan_builder_page", None)
    if page is None or page.page is not context.page:
        page = StudentAIPlanBuilderPage(context.page)
        context.student_ai_plan_builder_page = page
    return page


@then('user should be able to see the "Welcome to Wadhwani Skilling.AI" section')
def validate_welcome_section(context):
    _page(context).validate_welcome_section()
    attach_screenshot(context.page, "Validated the welcome section")


@given('the user validates the user name on the welcome section')
@then('the user validates the user name on the welcome section')
def validate_user_name(context):
    _page(context).validate_user_name()
    attach_screenshot(context.page, "Validated the welcome name")


@given('then user should be see and validates the "Exploring" , "Building skills" ,"Getting ready" and "Applying" CTA buttons with arrow icons')
@then('then user should be see and validates the "Exploring" , "Building skills" ,"Getting ready" and "Applying" CTA buttons with arrow icons')
def validate_ctas(context):
    _page(context).validate_ctas_and_arrow_icons()
    attach_screenshot(context.page, "Validated AI Plan Builder CTAs")


# "Then the user should be able to see the "Jobs Connect" ..." resolves through the
# generic visibility step in business_planner_steps; only the Given form lives here.
@given('the user should be able to see the "Jobs Connect" section with disable section and validates this jobs connect section')
def validate_jobs_connect_section(context):
    _page(context).validate_jobs_connect_section()
    attach_screenshot(context.page, "Validated the Jobs Connect section")


@given('the user clicks on the "Exploring" CTA button and validates the navigation or behaviour accordingly')
@then('the user clicks on the "Exploring" CTA button and validates the navigation or behaviour accordingly')
def click_explore_careers(context):
    _page(context).validate_cta_navigation("Exploring")
    attach_screenshot(context.page, "Validated the Exploring CTA navigation")


@when('the user clicks on "Exploring" CTA button')
def click_exploring_cta(context):
    _page(context).click_cta("Exploring")
    attach_screenshot(context.page, "Clicked the Exploring CTA")


@given('user on "Exploring" ai conversation page')
def ensure_explore_careers_conversation(context):
    _page(context).ensure_conversation_page("Exploring")


@then('user shoudle be able to see the "Genie ai plan builder" popup')
def validate_genie_popup(context):
    _page(context).validate_genie_popup()


@then("the user clicks on the Next button")
def click_popup_first_next(context):
    _page(context).click_popup_next("first")


@then("the user will get the second screen with Next button and clicks on the Next button")
def click_popup_second_next(context):
    _page(context).click_popup_next("second")


@then("user will get the third screen with Start button and user clicks on the Start button")
def click_popup_start(context):
    _page(context).click_popup_start()


@then("user should be able to land on the coversation screen")
def validate_conversation_screen(context):
    _page(context).validate_conversation_screen()
    attach_screenshot(context.page, "AI Plan Builder conversation page")


@given('the user clicks on the input field and enters "{prompt}" and wait for the response')
@given('the user clicks on the AI input field and enters "{prompt}" and wait for the response')
@then('the user clicks on the AI input field and enters "{prompt}" and wait for the response')
def send_explore_careers_prompt(context, prompt):
    _page(context).send_message_and_wait(prompt)
    attach_screenshot(context.page, "Sent the Explore careers prompt and received a response")


@then("user should be able to see the list of career options")
def validate_career_options(context):
    _page(context).validate_career_options()
    attach_screenshot(context.page, "Validated career options")


@then("user should be able to see 4 highest qualification options. And the user should be able click on a one of the options in the list in order for each new user creation. And then wait for the response")
def validate_qualification_options(context):
    _page(context).validate_four_qualification_options_and_select_first()
    attach_screenshot(context.page, "Selected the first qualification option")


@then("user should be able to see 4 field options for selected qualification and then select the third option from the list")
def validate_field_options(context):
    _page(context).validate_four_field_options()
    attach_screenshot(context.page, "Validated four field options")


@then("the user clicks on the third option from the listand wait for the response")
def click_third_field_option(context):
    _page(context).click_third_option()
    attach_screenshot(context.page, "Selected the third field option")


@then("user should be able to see the kind of work interests under selected field option")
def validate_work_interests(context):
    _page(context).validate_work_interests()
    attach_screenshot(context.page, "Validated work interests")


@then('the user clicks on the input field and enters a message "{message}" in the Quick Chat input field and waits for the response')
@then('the user clicks on the AI input field and enters a message "{message}" in the Quick Chat input field and waits for the response')
def send_quick_chat_message(context, message):
    _page(context).send_quick_chat_message_and_wait(message)
    attach_screenshot(context.page, "Sent a Quick Chat message and received a response")


@then("user should be able to see the Quick Chat arrow")
def validate_quick_chat_arrow(context):
    _page(context).validate_quick_chat_arrow()
    attach_screenshot(context.page, "Validated the Quick Chat history arrow")


@then("the user clicks on the Quick Chat arrow")
def click_quick_chat_arrow(context):
    _page(context).click_quick_chat_arrow()
    attach_screenshot(context.page, "Opened the Quick Chat history")


@then("the user clicks on the Quick Chat option")
def click_quick_chat_option(context):
    _page(context).click_quick_chat_option()
    attach_screenshot(context.page, "Opened Quick Chat")


@then("the user clicks on the first previous chat from the list")
def select_first_quick_chat(context):
    _page(context).select_first_quick_chat()
    attach_screenshot(context.page, "Opened the first previous Quick Chat")


@then("user should be able to see the selected previous chat conversation in the Quick Chat window")
def validate_selected_quick_chat(context):
    _page(context).validate_selected_quick_chat()
    attach_screenshot(context.page, "Validated the selected Quick Chat conversation")


@then("user should be able to see the response from the AI")
def validate_quick_chat_response(context):
    _page(context).validate_response_received()
    attach_screenshot(context.page, "Validated the AI response")


@then("user clicks on the Genie ai plan builder back navigation arrow button again and lands on the home screen")
@then('user clicks on the "Genie ai plan builder" back navigation arrow button again and lands on the home screen')
def click_quick_chat_back_to_home(context):
    _page(context).click_back_and_validate_home(
        StudentAIPlanBuilderPage.GENIE_BACK_ARROW
    )
    attach_screenshot(context.page, "Returned home from Quick Chat")


@then("user should be able to see the Genie AI Plan Builder bottom card")
def validate_genie_bottom_card(context):
    _page(context).validate_genie_bottom_card()
    attach_screenshot(context.page, "Validated the Genie AI Plan Builder bottom card")


@then("the user clicks on the Genie AI Plan Builder bottom card with input field focused and mic icon visible")
@then('the user clicks on the "Genie AI Plan Builder" bottom card with input field focused and mic icon visible')
def focus_genie_bottom_card(context):
    _page(context).focus_genie_bottom_card_and_validate_controls()
    attach_screenshot(context.page, "Focused the Genie AI Plan Builder input")


@then('the user clicks on the input field and enters a message "{message}" and clicks on the send arrow button')
@then('the user clicks on the GENIE_AI_PLAN_BUILDER input field and enters a message "{message}" and clicks on the send arrow button')
@then('the user clicks on the "Genie AI Plan Builder"s input field and enters a message "{message}" and clicks on the send arrow button')
def send_genie_bottom_card_message(context, message):
    _page(context).enter_genie_message_and_send(message)
    attach_screenshot(context.page, "Sent a message from the Genie AI Plan Builder card")


@then("the user waits for the response")
def wait_for_response(context):
    _page(context).wait_for_response()
    attach_screenshot(context.page, "Validated AI response")


@then("user should be able to see the Genie AI Plan Builder conversation page")
def validate_genie_conversation_page(context):
    _page(context).validate_genie_conversation_page()
    attach_screenshot(context.page, "Validated the Genie AI Plan Builder conversation")


@then("the user clicks on the Genie ai plan builder back navigation arrow button and lands on the home screen")
@then('the user clicks on the "Genie ai plan builder" back navigation arrow button and lands on the home screen')
def click_genie_back_to_home(context):
    _page(context).click_back_and_validate_home(
        StudentAIPlanBuilderPage.GENIE_BACK_ARROW
    )
    attach_screenshot(context.page, "Returned home from Genie AI Plan Builder")


@then("then wait for the response")
def wait_for_legacy_response(context):
    _page(context).wait_for_response()
    attach_screenshot(context.page, "Validated AI response")


@then("user clicks on Genei ai plan builder back navigation arrow button and lands on the home screen")
@then("user clicks on the Genei ai plan builder back navigation arrow button and lands on the home screen")
@then('user clicks on "Genie ai plan builder" back navigation arrow button and lands on the home screen')
@then('user clicks on the "Genie ai plan builder" back navigation arrow button and lands on the home screen')
def click_back_to_home(context):
    _page(context).click_back_and_validate_home(
        StudentAIPlanBuilderPage.PLAN_BUILDER_BACK_ARROW
    )
    attach_screenshot(context.page, "Returned to the home screen")


@then("user should be able to see Resume status bar in home screen and click on the Resume button")
def resume_plan(context):
    _page(context).resume_conversation()
    attach_screenshot(context.page, "Resumed the AI Plan Builder conversation")


@then("user should be able to see the AI Plan Builder conversation page with the previous conversation resumed")
def validate_resumed_conversation(context):
    _page(context).validate_resumed_conversation()
    attach_screenshot(context.page, "Validated the resumed conversation")


@then("user waits for the page to load and see the previous conversation chat screen")
def wait_for_previous_conversation(context):
    _page(context).validate_resumed_conversation()
    attach_screenshot(context.page, "Loaded the previous conversation")


@then("user clicks on the back arrow again and lands on the home screen")
def click_back_to_home_again(context):
    _page(context).click_back_and_validate_home()
    attach_screenshot(context.page, "Returned home after resuming the plan")


@then("the user clicks on the delete menu for the AI Plan Builder card")
@then("the user clicks on the AI plan delete menu for the AI Plan Builder card")
def click_delete_menu(context):
    _page(context).click_delete_menu()
    attach_screenshot(context.page, "Opened the AI Plan Builder delete menu")


@then("the user clicks on the delete button for the AI Plan Builder card")
@then("the user clicks on the AI plan delete button for the AI Plan Builder card")
def click_delete_menu_item(context):
    _page(context).click_delete_plan_menu_item()
    attach_screenshot(context.page, "Selected delete plan")


@then('the user confirms the deletion by clicking on the "Delete Plan" button')
def confirm_delete(context):
    _page(context).confirm_delete_plan()
    attach_screenshot(context.page, "Confirmed AI Plan Builder deletion")


@then('user should be able to see the "AI Plan Builder" 4 options screen freshly again on the home page')
def validate_fresh_plan_options(context):
    _page(context).validate_fresh_plan_options()
    attach_screenshot(context.page, "Validated the fresh AI Plan Builder options")


@then('user should not be able to see the "AI Plan Builder" card on the home page')
def validate_plan_card_deleted(context):
    _page(context).validate_plan_card_deleted()
    attach_screenshot(context.page, "Validated AI Plan Builder card deletion")
