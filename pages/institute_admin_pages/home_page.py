import re

from playwright.sync_api import TimeoutError as PlaywrightTimeoutError

from locators.common_locators.common_notifications_locators import CommonNotificationLocators
from locators.institute_admin_locators.batch_mode_selfserve_mode_locators import (
    BatchModeAndSelfServeModeLocators as BatchLocators,
)
from locators.institute_admin_locators.home_locators import HomeLocators
from pages.base_page import BasePage, LONG_TIMEOUT
from utils.logger import log


class InstituteAdminHomePage(BasePage):
    DEFAULT_TIMEOUT = LONG_TIMEOUT

    def navigate_to_dashboard(self):
        self.click_home_menu()
        self.validate_any_visible(
            [HomeLocators.HOME_MENU, HomeLocators.WADHWANI_LOGO],
            "Institute Admin dashboard",
            timeout=LONG_TIMEOUT,
        )

    def click_home_menu(self):
        self.click_required([HomeLocators.HOME_MENU], "Home menu")

    def navigate_help_support(self):
        support = self.wait_for_visible(HomeLocators.SUPPORT_MENU, timeout=LONG_TIMEOUT)
        self.show_element(support)
        with self.page.context.expect_page() as page_info:
            support.click()
        support_page = page_info.value
        support_page.wait_for_load_state("domcontentloaded")
        support_page.close()
        self.page.bring_to_front()

    def check_notifications_and_chat(self):
        self.click_required([HomeLocators.NOTIFICATIONS_MENU], "Notifications menu")
        self.validate_any_visible(
            [CommonNotificationLocators.VALIDATE_NOTIFICATION_CONTAINER],
            "Notifications panel",
        )
        self.click_required(
            [
                "//img[contains(@class,'notification__title__cross')]",
                "//button[contains(@aria-label,'Close')]",
            ],
            "Close notifications panel",
        )

    def click_profile_icon(self):
        self.click_required([HomeLocators.PROFILE_MENU], "Profile icon")

    def edit_profile_details(self):
        first_name = self.page.locator(HomeLocators.FIRST_NAME).first
        if not self.is_visible(HomeLocators.FIRST_NAME, timeout=3000):
            self.click_first_visible(
                [HomeLocators.MY_PROFILE, "//span[contains(.,'My Profile')]"],
                "My Profile",
                timeout=3000,
            )
        if not self.is_visible(HomeLocators.FIRST_NAME, timeout=3000):
            self.click_required(
                [
                    HomeLocators.EDIT_PROFILE,
                    HomeLocators.EDIT_BUTTON,
                    "//button[normalize-space()='Edit' or .//span[normalize-space()='Edit']]",
                ],
                "Edit profile",
                timeout=LONG_TIMEOUT,
            )
        first_name.wait_for(state="visible", timeout=LONG_TIMEOUT)

        current_name = (first_name.input_value() or "").strip()
        match = re.match(r"^(.*?)(\d+)$", current_name)
        if match:
            next_name = f"{match.group(1) or 'InstituteAdminAuto'}{int(match.group(2)) + 1}"
        else:
            next_name = f"{current_name or 'InstituteAdminAuto'}1"
        first_name.fill(next_name)
        self.click_required(
            [
                HomeLocators.SAVE_BUTTON,
                "(//button[normalize-space()='Update'])[1]",
            ],
            "Save profile",
            timeout=LONG_TIMEOUT,
        )
        log.info("Updated Institute Admin first name: %s", next_name)

    def open_calendar_from_account_menu(self):
        self.click_required([HomeLocators.ACCOUNTS_MENU_TRIGGER], "Accounts menu")
        self.click_required([HomeLocators.CALENDER_MENU], "Calendar")

    def navigate_to_home(self):
        self.click_home_menu()
        self.validate_any_visible(
            [HomeLocators.HOME_MENU, HomeLocators.WADHWANI_LOGO],
            "Institute Admin home page",
            timeout=LONG_TIMEOUT,
        )

    def go_to_next_page(self):
        self.scroll_to_bottom()
        try:
            next_page = self.wait_for_visible(HomeLocators.NEXT_PAGE_BUTTON, timeout=5000)
        except PlaywrightTimeoutError:
            log.warning("Next page button is not available; skipping pagination.")
            return False
        if not next_page.is_enabled():
            log.warning("Next page button is disabled; skipping pagination.")
            return False
        self.click(HomeLocators.NEXT_PAGE_BUTTON, "Next page")
        self.wait_for_load(state="networkidle", timeout=LONG_TIMEOUT)
        return True

    def select_page_size(self, size):
        values = {
            25: "25",
            50: "50",
        }
        assert size in values, f"Unsupported page size: {size}"
        try:
            dropdown = self.wait_for_visible(HomeLocators.PAGE_SIZE_DROPDOWN, timeout=5000)
        except PlaywrightTimeoutError:
            log.warning("Page size dropdown is not available; skipping %s per page.", size)
            return False
        if not dropdown.is_enabled():
            log.warning("Page size dropdown is disabled; skipping %s per page.", size)
            return False
        option = dropdown.locator(f'option[value="{values[size]}"]')
        if option.count() == 0 or not option.first.is_enabled():
            log.warning("%s per page option is not available; skipping selection.", size)
            return False
        self.select_dropdown_option(
            HomeLocators.PAGE_SIZE_DROPDOWN,
            values[size],
            description="Page size dropdown",
        )
        selected_size = self.get_value(HomeLocators.PAGE_SIZE_DROPDOWN)
        assert selected_size == values[size], \
            f"Expected page size {size}, got {selected_size or 'no selection'}"
        self.wait_for_load(state="networkidle", timeout=LONG_TIMEOUT)
        return True

    def logout(self):
        self.click_required([HomeLocators.ACCOUNTS_MENU_TRIGGER], "Accounts menu")
        self.click_required([HomeLocators.LOGOUT_BUTTON], "Logout")

    def validate_institute_dropdown_options(self):
        """Click on institute list dropdown and validate options are displayed"""
        self.click_required(
            [BatchLocators.INSTITUTE_DROPDOWN],
            "Institute list dropdown"
        )
        self.validate_visible(
            BatchLocators.INSTITUTE_OPTION,
            "Institute dropdown options"
        )

    def select_institute_from_dropdown(self, institute_name):
        """Select a specific institute from the dropdown"""
        self.click_required([BatchLocators.INSTITUTE_OPTION], f"Institute: {institute_name}")
        self.wait_for_load()
