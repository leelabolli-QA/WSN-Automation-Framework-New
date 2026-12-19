import os
import subprocess
import sys
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

from pages.Newuser.student_ai_plan_builder_page import (
    OPTION_TIMEOUT,
    StudentAIPlanBuilderLocators,
    StudentAIPlanBuilderPage,
)


ROOT = Path(__file__).resolve().parents[1]


class StudentAIPlanBuilderTests(unittest.TestCase):
    def test_quick_chat_arrow_opens_history_without_clicking_twice(self):
        browser_page = Mock()
        browser_page.locator.return_value.count.return_value = 1
        page = StudentAIPlanBuilderPage(browser_page)
        with patch.object(page, "click") as click, \
                patch.object(page, "wait_for_visible") as wait, \
                patch.object(page, "is_visible", return_value=True):
            page.click_quick_chat_arrow()
            page.validate_quick_chat_history()

        click.assert_called_once_with(
            StudentAIPlanBuilderLocators.QUICK_CHAT_ARROW,
            "Quick Chat history arrow",
            timeout=OPTION_TIMEOUT,
        )
        self.assertEqual(wait.call_count, 2)
        wait.assert_called_with(
            StudentAIPlanBuilderLocators.FIRST_PREVIOUS_CHAT,
            timeout=OPTION_TIMEOUT,
        )

    def test_plan_builder_back_uses_updated_locator_and_validates_home(self):
        page = StudentAIPlanBuilderPage(Mock())
        with patch.object(page, "click") as click, \
                patch.object(page, "validate_any_visible") as validate:
            page.click_back_and_validate_home()

        click.assert_called_once_with(
            StudentAIPlanBuilderLocators.GENIE_AI_PLAN_BUILDER_BACK_NAVIGATION_ARROW,
            "Plan Builder back arrow",
            timeout=OPTION_TIMEOUT,
        )
        validate.assert_called_once_with(
            StudentAIPlanBuilderPage.HOME_LOCATORS,
            "Wadhwani Skilling.AI home section",
            timeout=OPTION_TIMEOUT // 3,
        )

    def test_resumed_conversation_waits_for_previous_prompt_to_be_visible(self):
        browser_page = Mock()
        page = StudentAIPlanBuilderPage(browser_page)
        page._pending_prompt = "My previous message"
        with patch.object(page, "wait_for_visible") as wait_for_input:
            page.validate_resumed_conversation()

        wait_for_input.assert_called_once_with(
            StudentAIPlanBuilderLocators.AI_INPUT_FIELD,
            timeout=OPTION_TIMEOUT,
        )
        browser_page.get_by_text.assert_called_once_with(
            "My previous message", exact=False
        )
        browser_page.get_by_text.return_value.first.wait_for.assert_called_once_with(
            state="visible", timeout=OPTION_TIMEOUT
        )

    def test_resumed_conversation_fails_when_previous_prompt_does_not_appear(self):
        browser_page = Mock()
        browser_page.get_by_text.return_value.first.wait_for.side_effect = TimeoutError(
            "Previous conversation not visible"
        )
        page = StudentAIPlanBuilderPage(browser_page)
        with patch.object(page, "wait_for_visible"), self.assertRaises(TimeoutError):
            page.validate_resumed_conversation()

    def test_updated_feature_has_no_undefined_steps(self):
        env = os.environ.copy()
        env.update(ENV="dev", PERSONA="newuser")
        result = subprocess.run(
            [
                sys.executable, "-m", "behave",
                str(ROOT / "features" / "student_AI_PlanBuilder.feature"),
                "--dry-run", "--no-skipped",
            ],
            cwd=ROOT,
            env=env,
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        # Behave 1.2.6 prints "0 undefined"; 1.3 omits zero counts.
        self.assertNotRegex(result.stdout, r"\b[1-9]\d* undefined")
        self.assertNotIn("UNDEFINED STEPS", result.stdout)
        self.assertIn("student_ai_plan_builder_steps.py", result.stdout)


if __name__ == "__main__":
    unittest.main()
