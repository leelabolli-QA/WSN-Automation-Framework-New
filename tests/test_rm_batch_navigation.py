import unittest
from unittest.mock import Mock, patch

from features.steps.rm_steps.all_batches_steps import step_click_first_active_assigned_batch
from pages.rm_pages.all_batches_page import RMAllBatchesPage


class RMBatchNavigationTests(unittest.TestCase):
    def setUp(self):
        self.page = RMAllBatchesPage(Mock())
        self.page._go_to_home_menu = Mock()
        self.page.validate_any_visible = Mock()
        self.page.click_first_visible = Mock()
        self.page.click_required = Mock()

    def test_assigned_batch_is_confirmed_before_success(self):
        self.page.click_first_visible.return_value = True

        self.assertTrue(self.page.click_first_assigned_batch())

        self.page.click_required.assert_not_called()
        self.assertEqual(self.page.validate_any_visible.call_args.args[1], "Batch details screen")

    def test_all_batches_fallback_is_confirmed_before_success(self):
        self.page.click_first_visible.return_value = False

        self.assertTrue(self.page.click_first_assigned_batch())

        self.assertEqual(self.page.click_required.call_count, 2)
        self.assertEqual(
            [args.args[1] for args in self.page.validate_any_visible.call_args_list],
            ["Assigned Batches section", "All Batches page did not load", "Batch details screen"],
        )

    def test_missing_batch_details_fails_instead_of_skipping(self):
        self.page.click_first_visible.return_value = True
        self.page.validate_any_visible.side_effect = [
            Mock(), AssertionError("Batch details screen is not visible")
        ]

        with self.assertRaisesRegex(AssertionError, "Batch details screen is not visible"):
            self.page.click_first_assigned_batch()

    def test_missing_fallback_batch_surfaces_error(self):
        self.page.click_first_visible.return_value = False
        self.page.click_required.side_effect = [
            None, AssertionError("First batch row is not visible/clickable")
        ]

        with self.assertRaisesRegex(AssertionError, "First batch row"):
            self.page.click_first_assigned_batch()

        self.assertEqual(self.page.click_required.call_count, 2)

    def test_active_batch_alias_returns_result(self):
        self.page.click_first_assigned_batch = Mock(return_value=True)

        self.assertTrue(self.page.click_first_active_batch())
        self.page.click_first_assigned_batch.assert_called_once_with()

    def test_shared_step_continues_after_batch_opens(self):
        context = Mock()
        with patch("features.steps.rm_steps.all_batches_steps.RMAllBatchesPage") as page_class, \
                patch("features.steps.rm_steps.all_batches_steps.attach_screenshot") as screenshot:
            page_class.return_value.click_first_assigned_batch.return_value = True

            step_click_first_active_assigned_batch(context)

        page_class.return_value.click_first_assigned_batch.assert_called_once_with()
        context.scenario.skip.assert_not_called()
        screenshot.assert_called_once()

    def test_shared_step_propagates_navigation_failure(self):
        context = Mock()
        with patch("features.steps.rm_steps.all_batches_steps.RMAllBatchesPage") as page_class, \
                patch("features.steps.rm_steps.all_batches_steps.attach_screenshot") as screenshot:
            page_class.return_value.click_first_assigned_batch.side_effect = AssertionError(
                "Batch details screen is not visible"
            )

            with self.assertRaisesRegex(AssertionError, "Batch details screen is not visible"):
                step_click_first_active_assigned_batch(context)

        context.scenario.skip.assert_not_called()
        screenshot.assert_not_called()


if __name__ == "__main__":
    unittest.main()
