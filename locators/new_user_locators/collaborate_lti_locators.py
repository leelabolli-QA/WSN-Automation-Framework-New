class CollaborateLtiLocators:
    #####New user creation and home page validations##############
        EXPLORE_THINGS_TO_DO_HEADING = "//h4[text()='Explore things to do']"
        COURSES_AND_PROGRAMS_HEADING = "//h6[text()='Programs & Courses']"
        MY_CAREER_ADVISOR_HEADING = "//h6[text()='My Career Advisor']"
        PERSONAL_PITCH_TRAINER_HEADING = "//h6[text()='Personal Pitch Trainer']"
        INTERVIEW_COACH_HEADING = "//h6[text()='Interview Coach']"
        FORUMS_HEADING = "//h6[text()='Forums']"
        COURSES_OFFERED_BY_WADHWANI_FOUNDATION_HEADING = (
            "//h6[text()='Programs & Courses recommended by your institute']"
            "|//h1[contains(@class,'subpage-back-header__title')]"
            "[normalize-space()='Programs & Courses']"
        )
        CAROUSEL_RIGHT_ARROW_BUTTON = "//button[@class='react-multiple-carousel__arrow react-multiple-carousel__arrow--right ']"
        DEV_COLLABORATE_ACTIVITY_HEADING = "(//h4[normalize-space()='Collaborate with Assessments'])[1]"
        COURSE_OVERVIEW_INFO_TRIGGER = "//button[@data-testid='course-details.header.overview-trigger']"
        COURSE_OVERVIEW_MODAL = "//div[contains(@class,'course-details-header__overview-modal')]"
        COURSE_OVERVIEW_MODAL_CLOSE = (
              "//div[contains(@class,'course-details-header__overview-modal')]"
              "//button[contains(@class,'responsive-drawer__close')]"
          )
        ABOUT_COURSE_PANEL = "//section[contains(@class,'about-course-panel')]"
        COURSE_OVERVIEW_IMAGE_SECTION = "//img[contains(@class,'about-course-panel__thumb')]"
        COURSE_DURATION = "//span[@data-testid='course-details.about.duration']"
        COURSE_OVERVIEW_HEADING = COURSE_OVERVIEW_INFO_TRIGGER
        COURSE_CONTENT_HEADING = "//div[contains(@class,'Detail-parentTab-wrapper')]"
        COURSE_CURRICULUM_SECTION = "//section[@id='course-details-toc']"  
        PERFORMANCE_HEADING = (
            "//div[contains(@class,'course-completion-panel')]"
            "|//span[contains(@class,'scoreText')]"
        )
        ENROLL_NOW_BUTTON = "//button[normalize-space()='Enroll Now']"
        ENROLL_NOW_BUTTON_ON_COURSE = "//button[contains(@class,'enroll_now_btn')]"
        NOT_NOW_BUTTON = "//button[normalize-space()='Not now']"
        ENROLL_NOW_BUTTON_SECOND = "(//button[normalize-space()='Enroll Now'])[2]"
        ACCOUNTS_ICON="(//img[@class='wf_image header_profile_menu_trigger__icon no-js-svg%3e'])[1]"
        PROFILE_ICON="(//div[@role='button'])[1]"
        JOIN_A_BATCH_SECTION="(//div[@class='header-join-batch-card header-join-batch-card--dropdown'])[1]"
        BATCH_KEY_INPUT_FIELD="(//input[@placeholder='Enter code here'])[1]"
        ENROLL_BUTTON="(//button[normalize-space()='Enroll'])"
        
        
        #####################################Collaborate activity Locators###################################################

       
VOCATIONAL_POPUP="(//div[@class='expected-completion-modal'])[1]"
TRADE_VOCATIONAL_FIELD="(//div[@class='expected-completion-modal__trade-section'])[1]"
VOCATIONAL_INPUT_FIELD="(//input[@placeholder='Search your trade or vocational course'])[1]"
FIRST_OPTION="//div[@data-testid='app-select.option.Computer Hardware & Network Maintenance']//div[@class='ant-select-item-option-content']"
EXPECTED_PROGRAM_COMPLETION_SECTION="(//div[@class='expected-completion-modal__completion-section'])[1]"
MONTHS_DROPDOWN="(//div[@class='ant-select-selection-overflow'])[2]"
FIRST_MONTH_OPTION="(//div[@class='ant-select-item-option-content'])[1]"
YEAR_DROPDOWN="(//div[@class='ant-select-selection-overflow'])[3]"
FIRST_YEAR_OPTION="(//div[@class='ant-select-item ant-select-item-option'])[1]"
SUBMIT_BUTTON="//button[normalize-space()='Submit']"
COLLABORATE_MODULE_HEADING="//button[@id='base-ui-:rdl:']"
COLLABORATE_LESSON_DROPDOWN="//div[@class='newAccor_children_subsection_container false']"
COLLABORATE_START_BUTTON="//span[normalize-space()='Start']"
COLLABORATE_RESUME_BUTTON="//span[normalize-space()='Result']"
PAIR_ACTIVITY_CARD="//p[normalize-space()='Pair Activity']"
GROUP_ROLE_PLAY_CARD="//p[normalize-space()='Group Role Play']"
GROUP_CASE_STUDY_CARD="//p[normalize-space()='Group Case Study']"
PARTICIPANTS_SECTION="//h4[normalize-space()='Participants']"
BACKGROUND_INFORMATION_SECTION="//h4[normalize-space()='Background Information']"
BACKGROUND_INFORMATION_SPEAKER_ICON="//img[starts-with(@id,'azure-speaker-on-')]"
ACTIVITY_INSTRUCTIONS="//h4[normalize-space()='Activity Instructions']"
ACTIVITY_INSTRUCTION_SPEAKER_ICON="//img[starts-with(@id,'azure-speaker-on-')]"
I_ICON="(//*[name()='svg'][@class='lucide lucide-info'])[1]"
CERTIFICATE_PROGRESS_SECTION="(//div[@class='certificate-progress certificate-progress--full certificate-progress-section__progress'])[1]"
COLLABORATE_SECOND_START_BUTTON="//button[normalize-space()='START']"
VIEW_ACTIVITY_ARROW="//td[@class='activity-play-action']//p[normalize-space()='View Activity']"
REFLECT_ON_THE_ACTIVITY_BUTTON="//button[normalize-space()='Reflect on the activity']"
LESSON_THIRD_CHIP_CARD="(//p[@class='para1 regular student-text'])[3]"
INPUT_FIELD="//input[@id='reflection-normal-input']"
SEND_ICON="//img[@alt='interviewCoachSendIcon']"
FEEDBACK_SECTION="//div[@class='collaborate-feedback-container']"
COLLABORATE_ACTIVITIES_BACK_ARROW_ICON="//div[contains(@class,'back-arrow-section')]"
ROLEPLAY_FIRST_CHIPCARD="(//p[contains(@class,'para1 regular student-text')])[1]"
CONCEPT_FIRST_CHIP_CARD="(//p[contains(@class,'para1 regular student-text')])[5]"
STUDENT_THIRD_CHIP_CARD="(//p[@class='para1 regular student-text'])[3]"
COLLABORATE_BACK_ARROW="//img[@class='wf_image back-btn false no-js-ArrowLeftDark']"
CASE_STUDY_SECTION="//h4[normalize-space()='Case Study']"
SPEAKER_ICON="//img[starts-with(@id,'azure-speaker-on-')]"
QUESTIONAS_OF_DISCUSSION_SECTION="//h4[normalize-space()='Questions for discussion']"




