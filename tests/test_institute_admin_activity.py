import unittest
from unittest.mock import Mock

from locators.institute_admin_locators.batch_mode_selfserve_mode_locators import (
    BatchModeAndSelfServeModeLocators,
)
from pages.institute_admin_pages.batch_mode_selfserve_page import InstituteAdminBatchPage


class InstituteAdminAssessmentTests(unittest.TestCase):
    def setUp(self):
        self.page = InstituteAdminBatchPage(Mock())
        self.page.element = Mock()
        self.page.scroll_to_bottom = Mock()
        self.page.click_required = Mock()

    def test_scrolls_if_quiz_row_is_not_visible(self):
        self.page.element.return_value.is_visible.return_value = False

        self.page.expand_assessment_activity()

        self.page.scroll_to_bottom.assert_called_once_with()
        self.page.click_required.assert_called_once_with(
            [BatchModeAndSelfServeModeLocators.QUIZ_PLUSICON], "Quiz activity"
        )

    def test_does_not_scroll_to_bottom_when_quiz_row_is_visible(self):
        self.page.element.return_value.is_visible.return_value = True

        self.page.expand_assessment_activity()

        self.page.scroll_to_bottom.assert_not_called()
        self.page.click_required.assert_called_once_with(
            [BatchModeAndSelfServeModeLocators.QUIZ_PLUSICON], "Quiz activity"
        )

    def test_missing_quiz_row_still_fails_after_scrolling(self):
        self.page.element.return_value.is_visible.return_value = False
        self.page.click_required.side_effect = AssertionError("Quiz activity is not visible/clickable")

        with self.assertRaisesRegex(AssertionError, "Quiz activity"):
            self.page.expand_assessment_activity()

        self.page.scroll_to_bottom.assert_called_once_with()


if __name__ == "__main__":
    unittest.main()
