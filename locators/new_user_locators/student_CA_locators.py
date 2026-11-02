class StudentCALocators:
    COMPLETION_POPUP_CLOSE_BUTTON = "//button[@class='cm-close-btn']"
    MATCHED_ROLE = "//div[text()='Matched Roles']"
    PASSIONS_HEADER = "//h4[text()='Passions']"
    REVIEW_BUTTON = "//button[text()='Review']"
    SUBMIT_BUTTON = "//button[text()='Submit']"
    PROFILE_HEADER = "//h4[normalize-space()='Profile']"
    INTERESTS_CARD = "(//img[@class='wf_image qmc-icon no-js-svg%3e'])[1]"
    APTITUDES_CARD = "(//div[@class='questionnaire-mini-card qmc-completed'])[2]"
    VALUES_CARD = "(//div[@class='questionnaire-mini-card qmc-completed'])[3]"
    REATTEMPT_BUTTONS = "//button[text()='Reattempt']"
    INTERESTS_REATTEMPT_BUTTON = "(//button[text()='Reattempt'])[1]"
    APTITUDES_REATTEMPT_BUTTON = "(//button[text()='Reattempt'])[2]"
    VALUES_REATTEMPT_BUTTON = "(//button[text()='Reattempt'])[3]"
    QUESTIONNAIRES_CHOOSE_BUTTON = "(//button[text()='Choose'])[1]"
    SLIDER_CHOOSE_BUTTON = "(//button[text()='Choose'])[2]"
    RETAKE_BUTTON = "//button[text()='Retake']"
    QUESTION_SLIDER = "//div[@role='slider']"
    CHOOSE_SLIDER_OPTION_9 = "//div[@role='slider']"
    BACK_ARROW = "//img[@class='wf_image back-arrow no-js-svg%3e']"
    GO_TO_MATCHED_ROLES_BUTTON = "//span[text()='Go to Matched Roles']"
    WITHOUT_COLLEGE_DEGREE = "//span[text()='Without College Degree']"
    WITH_COLLEGE_DEGREE = "//span[normalize-space(text())='With College Degree']"
    VALIDATE_RECOMMENDED_ROLES_PASSION_HEADER_MATCHED_COUNT = "(//span[@class='header-count'])[1]"
    VALIDATE_RECOMMENDED_ROLES_QUESTIONNAIRES_HEADER_MATCHED_COUNT = "(//span[@class='header-count'])[2]"
    SEARCH_ROLES_HEADER = "//h4[contains(@class,'tab-title') and normalize-space()='Search Roles']"
    SEARCH_ROLES_INPUT = "//input[@placeholder='Search for a Job Role']"
    VALIDATE_RESULTS_HEADER = "//h4[text()='Results']/following::h4[1]"
    ADD_SAVE = "(//h4[text()='Save'])[1]"
    FIRST_RESULT_SAVED_STATE = "(//h4[text()='Saved'])[1]"
    SAVED_MENU_HEADER = "//h4[contains(@class,'tab-title') and normalize-space()='Saved']"
    COMPARE_ROLES = "//button[@class='compare-sticky-strip__btn']"
    FIRST_FAV_CHECKBOX = "(//div[@class='fav-checkbox'])[1]"
    SECOND_FAV_CHECKBOX = "(//div[@class='fav-checkbox'])[2]"
    COMPARE_BUTTON = "//button[contains(text(),'Compare')]"
    SHARE_REPORT_HEADER = "//h4[contains(@class,'tab-title') and normalize-space()='Share Report']"
    SHARE_REPORT_BUTTON = "//span[text()='Share']"
    SELF_REVIEW_TAB = "//div[text()='Self Review']"
    MATCHED_ROLES_TAB = "(//div[text()='Matched Roles'])[2]"
    SAVED_ROLES_TAB = "//div[@class='menu-container  selected']"
    REMOVE_SAVED_JOB = "//h4[text()='Saved']"
    HELP_ICON = "//button[text()='Help?']"
    ABOUT_MENU_ITEM = (
        "//div[contains(@class,'ant-dropdown') and "
        "not(contains(@class,'ant-dropdown-hidden'))]//h1[text()='About']"
    )
    RECOMMENDED_ROLES_HEADER = "//h4[normalize-space(text())='Recommended Roles']"
    WHY_THIS_RECOMMENDATION = "//h4[normalize-space(text())='Why this recommendation?']"
    NO_RELATED_JOBS = "//*[normalize-space(text())='No Related Jobs']"
    SAVED_ROLES_HEADER = "//*[contains(text(),'Saved Roles')]"
    COMPARE_ROLES_LINK = "//div[normalize-space(text())='Compare roles']"
    ABOUT_APP_TITLE = "//h3[normalize-space(text())='My Career Advisor']"
    ABOUT_KEY_FEATURES = "//h4[normalize-space(text())='Key Features:']"
    ROLE_CARD = "//div[contains(@class,'role-container')]"
    ART_AND_DESIGN_HEADER = "//span[text()='Arts & Design']"
    DRAWING_AND_ILLUSTRATION_INPUT = "//span[text()='Drawing & Illustration']"
    FASHION_DESIGN_INPUT = "//span[text()='Fashion Design']"
    CLOSE_PASSION_BUTTON = "//button[text()='✕']"
    BUSINESS_AND_MARKETING_HEADER = "//span[text()='Business & Marketing']"
    E_COMMERCE_OPTION = "//span[text()='E‑commerce']"
    PASSIONS_SUBMIT_BUTTON = "//button[text()='Submit']"
    PICK_MALE_CHARACTER_IMAGE = "//div[contains(@class,'cs-char-img-wrap--male')]"
    PICK_FEMALE_CHARACTER_IMAGE = "//div[contains(@class,'cs-char-img-wrap--female')]"
    QUESTIONNARIES_IFRAME = "iframe.qv2-iframe"
    CHOOSE_ONE_CARD= "(//div[@class='scenario-card'])[1]"
    FUN_EMOJI_CARD="(//div[@class='fun-meter-card-h'])[2]"
    TWO_CARDS_PRESENT="(//div[@class='forced-card selected'])[1]"
    # Answer-card layouts vary per question (multi-card scenario, emoji fun-meter,
    # 2-card forced choice). Match every card in each layout - selected or not - so
    # the flow can pick an unselected one and keep the Next button enabled.
    SCENARIO_CARDS = "//div[contains(@class,'scenario-card')]"
    FUN_EMOJI_CARDS = "//div[contains(@class,'fun-meter-card-h')]"
    FORCED_CARDS = "//div[contains(@class,'forced-card')]"
    ILLUSTRATED_SCENARIO_CARDS = "//div[@class='illustrated-scenario-card']"
    ANY_QUESTION_CARD = ("//div[contains(@class,'scenario-card') or "
                         "contains(@class,'fun-meter-card-h') or "
                         "contains(@class,'forced-card') or "
                         "contains(@class,'illustrated-scenario-card')]")
    GOT_IT_BUTTON = (
        "//button[contains(translate(normalize-space(.),'GOTI','goti'),'got it')]"
        " | //*[@role='button'][contains(translate(normalize-space(.),'GOTI','goti'),'got it')]"
        " | //span[normalize-space(text())='Got It']"
    )
    FIRST_JOBSECTOR_CONTAINER = "(//div[@class='sector-container'])[1]"
    LIKE_THIS_IMAGE = "//td[@class='imgTd']"
    FIRST_SAVE_BUTTON = "//span[text()='Save']"
    FIRST_BACK_BUTTON = "//button[@class='jrd-subnav__back']"
    #the feedback popup appears at anytime if the popup comes below are the locators till close button
    FEEDBACK_POPUP = "//div[@class='mca-step active']"
    MCA_STARS = "//div[@id='mca-stars']"
    # Feedback popup's own "Next" (a button), kept separate from the welcome
    # popup's "Next" span above.
    FEEDBACK_NEXT_BUTTON = "//button[text()='Next']"
    NEXT_BUTTON = "//button[text()='Next']"
    CLOSE_BUTTON="//button[text()='Close']"
    SECOND_JOBSECTOR_CONTAINER = "(//div[@class='sector-container'])[2]"
    SECOND_SAVE_BUTTON = "//span[text()='Save']"
    SECOND_BACK_BUTTON = "//button[@class='jrd-subnav__back']"
    THIRD_JOBSECTOR_CONTAINER = "(//div[@class='sector-container'])[3]"
    THIRD_SAVE_BUTTON = "//span[text()='Save']"
    THIRD_BACK_BUTTON = "//button[@class='jrd-subnav__back']"
    CONGRATULATIONS_CA_POPUP = "//div[@class='ant-modal-body']"
    CLOSE_CONGRATULATIONS_CA_POPUP_BUTTON = "//button[text()='✕']"
    # Logout: open the header profile menu, then click Logout. Returns to the
    # login/landing page (Login button visible).
    PROFILE_ICON = "//div[contains(@class,'profile_container')]"
    # Clicking the avatar TOGGLES the dropdown; this detects that the menu is
    # actually open. The items (My Profile / About / Logout) all render as <h1>
    # inside the ant-dropdown (matches Home_page_locators / login_locators).
    PROFILE_MENU_ITEM = ("//div[contains(@class,'ant-dropdown') and "
                         "not(contains(@class,'ant-dropdown-hidden'))]//h1")
    # Logout entry, scoped to the open dropdown so it can't collide with any other
    # "Logout" text on the page.
    LOGOUT_BUTTON = ("//div[contains(@class,'ant-dropdown') and "
                     "not(contains(@class,'ant-dropdown-hidden'))]//h1[text()='Logout']")
    LOGIN_BUTTON = "(//button[text()='Login'])[1]"

        # A recommended role card on the Matched Roles page - the entry point.
    ROLE_CONTAINER = "//div[contains(@class,'role-container')]"

    # Tabs
    ABOUT_TAB = "//div[normalize-space(text())='About']"
    CAREER_PATHWAYS_TAB = "//div[normalize-space(text())='Career Pathways']"
    PERSONAL_TRAITS_TAB = "//div[normalize-space(text())='Personal Traits']"
    EMPLOYERS_TAB = "//div[normalize-space(text())='Employers']"

    # About tab - job information accordions
    JOB_DESCRIPTION_HEADER = "//h4[normalize-space(text())='Job Description']"
    DAY_AT_WORK_HEADER = "//h4[normalize-space(text())='Day at Work']"
    ATTRACTIONS_HEADER = "//h4[normalize-space(text())='Attractions of this Job']"
    CHALLENGES_HEADER = "//h4[normalize-space(text())='Challenges of this Job']"
    HOW_TO_PREPARE_HEADER = "//h4[normalize-space(text())='How to Prepare for This Role']"
    # One collapse/expand chevron per accordion section (5 on the About tab).
    ACCORDION_ICONS = "//img[contains(@class,'accordion_icon')]"

    # About tab - availability / salary panel
    AVAILABILITY_AND_INCOME_HEADER = "//h4[normalize-space(text())='Potential Availability and Income']"
    ESTIMATED_SALARY_RANGE = "//p[normalize-space(text())='Estimated Salary Range:']"
    TIER_ONE_ROW = "//*[contains(text(),'Tier 1')]"

    # About tab - skill centres
    EXPLORE_SKILL_CENTRES = "//*[contains(text(),'Explore Skill Centres')]"
    VIEW_ALL_BUTTON = "//button[normalize-space(text())='View All']"

    # Career Pathways tab
    PURSUE_THIS_PATH_TEXT = "//span[normalize-space(text())='How do you pursue this path:']"

    # Personal Traits tab
    TOP_APTITUDES_HEADER = "//h4[normalize-space(text())='Top Aptitudes']"
    TOP_INTERESTS_HEADER = "//h4[normalize-space(text())='Top Interests']"
    TOP_VALUES_HEADER = "//h4[normalize-space(text())='Top Values']"

    # Employers tab
    POTENTIAL_EMPLOYERS_HEADER = "//h4[normalize-space(text())='Potential Employers']"

    SEARCH_ROLES_HEADER = "//h4[contains(@class,'tab-title') and normalize-space()='Search Roles']"
    SEARCH_ROLES_INPUT = "//input[@placeholder='Search for a Job Role']"
    VALIDATE_RESULTS_HEADER = "//h4[text()='Results']/following::h4[1]"
    ADD_SAVE = "(//h4[text()='Save'])[1]"
    FIRST_RESULT_SAVED_STATE = "(//h4[text()='Saved'])[1]"
    SAVED_MENU_HEADER = "//h4[contains(@class,'tab-title') and normalize-space()='Saved']"
    COMPARE_ROLES = "//button[@class='compare-sticky-strip__btn']"
    FIRST_FAV_CHECKBOX = "(//div[@class='fav-checkbox'])[1]"
    SECOND_FAV_CHECKBOX = "(//div[@class='fav-checkbox'])[2]"
    COMPARE_BUTTON = "//button[contains(text(),'Compare')]"
    SHARE_REPORT_HEADER = "//h4[contains(@class,'tab-title') and normalize-space()='Share Report']"
    SHARE_REPORT_BUTTON = "//span[text()='Share']"
    SELF_REVIEW_TAB = "//div[text()='Self Review']"
    MATCHED_ROLES_TAB = "(//div[text()='Matched Roles'])[2]"
    SAVED_ROLES_TAB = "//div[@class='menu-container  selected']"
    REMOVE_SAVED_JOB = "//h4[text()='Saved']"
    HELP_ICON = "//button[text()='Help?']"
    ABOUT_HEADER = "//h1[text()='About']"

    # Header avatar dropdown trigger (the same container the profile / logout
    # flows rely on).
    PROFILE_ICON = "//div[contains(@class,'profile_container')]"
    # First <h1> in the open avatar dropdown - used to detect that the menu
    # actually opened (the items "My Profile" / "About" / "Logout" all render as
    # <h1>).
    PROFILE_MENU_ITEM = ("//div[contains(@class,'ant-dropdown') and "
                         "not(contains(@class,'ant-dropdown-hidden'))]//h1")
    # The "About" item inside the open dropdown. Scoped to the open dropdown so
    # it does not collide with the About page heading of the same text.
    ABOUT_MENU_ITEM = ("//div[contains(@class,'ant-dropdown') and "
                       "not(contains(@class,'ant-dropdown-hidden'))]//h1[text()='About']")

    # ------------------------------------------------------------------
    # Recommended-roles filters, search edge cases, saved roles and About.
    # The file already had WITHOUT_COLLEGE_DEGREE, so WITH_COLLEGE_DEGREE is
    # its counterpart and lets the two filters be compared against each other.
    # ------------------------------------------------------------------
    WITH_COLLEGE_DEGREE = "//span[normalize-space(text())='With College Degree']"
    RECOMMENDED_ROLES_HEADER = "//h4[normalize-space(text())='Recommended Roles']"
    WHY_THIS_RECOMMENDATION_EXPAND_ICON = "(//img[@class='wf_image accordion_icon false no-js-MinusAccordian'])[1]"
    # One "Why this recommendation?" link per recommended role card.
    WHY_THIS_RECOMMENDATION = "//h4[normalize-space(text())='Why this recommendation?']"

    # Search: the empty-state message rendered when a query matches nothing.
    NO_RELATED_JOBS = "//*[normalize-space(text())='No Related Jobs']"

    # Saved / favourites page.
    SAVED_ROLES_HEADER = "//*[contains(text(),'Saved Roles')]"
    COMPARE_ROLES_LINK = "//div[normalize-space(text())='Compare roles']"

    # About page (reached from the avatar dropdown -> About).
    ABOUT_APP_TITLE = "//h3[normalize-space(text())='My Career Advisor']"
    ABOUT_KEY_FEATURES = "//h4[normalize-space(text())='Key Features:']"

    # A single role card, used on both the recommendations and search-results lists.
    ROLE_CARD = "//div[contains(@class,'role-container')]"
    JOBDETAILS_GO_BACK_ARROW_BUTTON="//button[@aria-label='Go back']"


   # COMPLETION_POPUP_CLOSE_BUTTON = "//button[@class='cm-close-btn']"
    #MATCHED_ROLE = "//div[text()='Matched Roles']"
    #PASSIONS_HEADER = "//h4[text()='Passions']"
    #REVIEW_BUTTON = "//button[text()='Review']"
    #ENVIRONMENT_NATURE_AND_ANIMALS_HEADER = "//span[text()='Environment, Nature & Animals']"
    #ANIMAL_CARE_AND_VETERINARY_INPUT= "//span[text()='Animal Care & Veterinary']"
    #ART_AND_DESIGN_HEADER = "//span[text()='Arts & Design']"
    #DRAWING_AND_ILLUSTRATION_INPUT = "//span[text()='Drawing & Illustration']"
    #FASHION_DESIGN_INPUT = "//span[text()='Fashion Design']"
    #CLOSE_PASSION_BUTTON = "//button[text()='✕']"
    #BUSINESS_AND_MARKETING_HEADER = "//span[text()='Business & Marketing']"
    #E_COMMERCE_OPTION = "//span[text()='E‑commerce']"
    #SUBMIT_BUTTON = "//button[text()='Submit']"
    #PROFILE_HEADER = "//h4[normalize-space()='Profile']"