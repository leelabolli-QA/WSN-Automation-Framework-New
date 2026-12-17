"""AI Plan Builder: the Genie intro popup step (features/student_AI_PlanBuilder.feature).

'user should be able to see the "Genie ai plan builder" popup' also fits the
generic 'user should be able to see the "{name}" popup' step in
collaborate_lti_steps.py. Behave tries step definitions in registration order,
and _load_nested_steps.py loads this folder alphabetically, so this file is
named to load before collaborate_lti_steps.py: the exact Genie wording is
claimed here and every other popup name still reaches the Collaborate step.
Behave matches text case-insensitively, so any capitalisation of
"Genie ai plan builder" lands here.
"""

from behave import then

from pages.Newuser.student_ai_plan_builder_page import StudentAIPlanBuilderPage
from utils.helpers import attach_screenshot


def _page(context):
    page = getattr(context, "student_ai_plan_builder_page", None)
    if page is None or page.page is not context.page:
        page = StudentAIPlanBuilderPage(context.page)
        context.student_ai_plan_builder_page = page
    return page


@then('user should be able to see the "Genie ai plan builder" popup')
def validate_genie_popup(context):
    _page(context).validate_genie_popup()
    attach_screenshot(context.page, "Validated the Genie AI Plan Builder popup")
