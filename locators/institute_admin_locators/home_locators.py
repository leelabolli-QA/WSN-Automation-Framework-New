class HomeLocators:
    WADHWANI_LOGO = "//img[@alt='wadhwani logo white color']"
    HOME_MENU="//div[@id='Home']"
    JOBS_CONNECT_MENU="//div[@id='Jobs']"
    CALENDER_MENU = "(//p[normalize-space()='Calendar'])[1]"
    SUPPORT_MENU = "//img[contains(@class,'no-js-MenuHelp')]"
    NOTIFICATIONS_MENU = "//img[contains(@class,'notification_icon')]"
    # Accounts (hamburger) menu trigger that opens the dropdown containing
    # Calendar / Messages & Discussions / Settings / Logout.
    ACCOUNTS_MENU_TRIGGER = "//button[@aria-label='Accounts menu'] | //img[contains(@class,'header_profile_menu_trigger__icon')]"
    # Avatar renders as ant-avatar-icon (photo) or ant-avatar-string (initials) depending on profile photo
    PROFILE_MENU = "(//span[contains(@class,'ant-avatar-icon') or contains(@class,'ant-avatar-string')])[1]"
    MY_PROFILE = "//h1[contains(text(),'My Profile')]"
    EDIT_PROFILE = "//span[text()='Edit']"
    EDIT_BUTTON = "//button[contains(@class,'edit-button') or normalize-space()='Edit' or .//span[normalize-space()='Edit']]"
    FIRST_NAME = "//input[@id='firstName'] | //input[@id='first-name']"
    SAVE_BUTTON="(//button[normalize-space()='Save'])[1]"
    LOGOUT_BUTTON = "(//p[normalize-space()='Logout'])[1]"
    NEXT_PAGE_BUTTON="//button[@class='ant-btn ant-btn-default page-nav page-next']"
    PAGE_SIZE_DROPDOWN="//select[@aria-label='per page']"
    PAGE_SIZE_25_OPTION="//select[@aria-label='per page']/option[@value='25']"
    PAGE_SIZE_50_OPTION="//select[@aria-label='per page']/option[@value='50']"

