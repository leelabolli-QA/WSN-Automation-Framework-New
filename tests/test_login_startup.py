import unittest
from unittest.mock import Mock, patch

from features import environment
from pages.base_page import NAVIGATION_TIMEOUT
from pages.common_pages.common_login_page import CommonLoginPage


class LoginStartupTests(unittest.TestCase):
    def test_shared_login_starts_after_navigation_commits(self):
        context = Mock()
        with patch.object(environment.Config, "get_credentials", return_value=("user", "password")), \
                patch("pages.common_pages.common_login_page.CommonLoginPage") as login_class:
            environment._login(context, "faculty")

        login = login_class.return_value
        login.open.assert_called_once_with(environment.Config.BASE_URL, wait_until="commit")
        login.click_get_started.assert_called_once_with()

    def test_get_started_waits_for_guest_button_before_clicking(self):
        login = CommonLoginPage(Mock())
        login.validate_text = Mock()
        login.click = Mock()

        login.click_get_started()

        login.validate_text.assert_called_once_with(
            login.login_locators.GET_STARTED_BUTTON, "get started", timeout=NAVIGATION_TIMEOUT
        )
        login.click.assert_called_once_with(login.login_locators.GET_STARTED_BUTTON, "Get Started button")

    def test_get_started_timeout_does_not_click(self):
        login = CommonLoginPage(Mock())
        login.validate_text = Mock(side_effect=TimeoutError("guest button not visible"))
        login.click = Mock()

        with self.assertRaisesRegex(TimeoutError, "guest button not visible"):
            login.click_get_started()

        login.click.assert_not_called()


if __name__ == "__main__":
    unittest.main()
