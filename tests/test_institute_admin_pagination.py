import unittest
from unittest.mock import Mock, patch

from playwright.sync_api import TimeoutError as PlaywrightTimeoutError

from features.steps.institute_admin_steps import step_select_self_serve_course
from locators.institute_admin_locators.home_locators import HomeLocators
from pages.institute_admin_pages.home_page import InstituteAdminHomePage


class InstituteAdminPaginationTests(unittest.TestCase):
    def setUp(self):
        self.page = InstituteAdminHomePage(Mock())
        self.page.scroll_to_bottom = Mock()
        self.page.wait_for_visible = Mock()
        self.page.click = Mock()
        self.page.select_dropdown_option = Mock()
        self.page.get_value = Mock()
        self.page.wait_for_load = Mock()

    def test_missing_and_disabled_next_page_are_skipped(self):
        self.page.wait_for_visible.side_effect = PlaywrightTimeoutError("not found")
        self.assertFalse(self.page.go_to_next_page())
        self.page.wait_for_visible.side_effect = None
        self.page.wait_for_visible.return_value.is_enabled.return_value = False
        self.assertFalse(self.page.go_to_next_page())
        self.page.click.assert_not_called()

    def test_enabled_next_page_is_clicked(self):
        self.page.wait_for_visible.return_value.is_enabled.return_value = True
        self.assertTrue(self.page.go_to_next_page())
        self.page.click.assert_called_once_with(HomeLocators.NEXT_PAGE_BUTTON, "Next page")

    def test_missing_or_disabled_page_size_controls_are_skipped(self):
        self.page.wait_for_visible.side_effect = PlaywrightTimeoutError("not found")
        self.assertFalse(self.page.select_page_size(25))
        self.page.wait_for_visible.side_effect = None
        dropdown = self.page.wait_for_visible.return_value
        dropdown.is_enabled.return_value = False
        self.assertFalse(self.page.select_page_size(25))
        dropdown.is_enabled.return_value = True
        option = dropdown.locator.return_value
        option.count.return_value = 0
        self.assertFalse(self.page.select_page_size(25))
        option.count.return_value = 1
        option.first.is_enabled.return_value = False
        self.assertFalse(self.page.select_page_size(25))
        self.page.select_dropdown_option.assert_not_called()

    def test_available_page_sizes_are_selected(self):
        dropdown = self.page.wait_for_visible.return_value
        dropdown.is_enabled.return_value = True
        option = dropdown.locator.return_value
        option.count.return_value = 1
        option.first.is_enabled.return_value = True
        for size in (25, 50):
            self.page.get_value.return_value = str(size)
            self.assertTrue(self.page.select_page_size(size))
            self.page.select_dropdown_option.assert_called_with(
                HomeLocators.PAGE_SIZE_DROPDOWN, str(size), description="Page size dropdown"
            )

    def test_interaction_errors_are_not_skipped(self):
        self.page.wait_for_visible.return_value.is_enabled.return_value = True
        self.page.click.side_effect = RuntimeError("click failed")
        with self.assertRaisesRegex(RuntimeError, "click failed"):
            self.page.go_to_next_page()

        self.page.select_dropdown_option.side_effect = RuntimeError("select failed")
        with self.assertRaisesRegex(RuntimeError, "select failed"):
            self.page.select_page_size(25)

    def test_selects_either_requested_course(self):
        context = Mock()
        with patch("features.steps.institute_admin_steps.InstituteAdminBatchPage") as page_class, \
                patch("features.steps.institute_admin_steps.attach_screenshot"):
            step_select_self_serve_course(context, "First course", "Second course")
        selectors = page_class.return_value.click_required.call_args_list[1].args[0]
        self.assertEqual(selectors, ['span:text-is("First course")', 'span:text-is("Second course")'])


if __name__ == "__main__":
    unittest.main()
