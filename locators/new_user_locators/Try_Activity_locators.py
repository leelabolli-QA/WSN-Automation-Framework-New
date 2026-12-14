class TryActivityLocators:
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
    DEV_TRY_ACTIVITY_HEADING = "//h4[text()='Dev-Try activity-Self serve']"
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
    VALIDATE_TRYACTIVITYMODULE_HEADING="(//p[contains(text(),'Try Activity')])[1]"
    VALIDATE_TRYACTIVITYLESSON_HEADING="(//p[contains(text(),'Try Activity')])[2]"
    DEV_TRY_ACTIVITY_1="(//span[normalize-space()='DEV :: Try Activity 1'])[1]"
    DEV_TRY_ACTIVITY_1_START_BUTTON="(//span[contains(@class,'text')][normalize-space()='Start'])[1]"
    DEV_TRY_ACTIVITY_1_RESUME_BUTTON="(//span[contains(@class,'text')][normalize-space()='Resume'])[1]"
    DEV_TRY_ACTIVITY_2="(//span[normalize-space()='DEV :: Try Activity 2'])[1]"
    DEV_TRY_ACTIVITY_2_START_BUTTON="(//span[contains(@class,'text')][normalize-space()='Start'])[2]"
    DEV_TRY_ACTIVITY_2_RESUME_BUTTON="(//span[contains(@class,'text')][normalize-space()='Resume'])[2]"
    DEV_TRY_ACTIVITY_3="(//span[normalize-space()='DEV :: Try Activity 3'])[1]"
    DEV_TRY_ACTIVITY_3_START_BUTTON="(//span[contains(@class,'text')][normalize-space()='Start'])[3]"
    DEV_TRY_ACTIVITY_3_RESUME_BUTTON="(//span[contains(@class,'text')][normalize-space()='Resume'])[3]"
    PICK_A_RENDOM_JOB_ROLE_FOR_ME_BUTTON="//span[contains(text(),'Pick a random job role for me')]"
    LET_ME_ENTER_MY_JOB_ROLE_BUTTON="//span[contains(text(),'Let me enter my job role')]"
    NEXT_BUTTON="//button[normalize-space()='Next']"
    TRY_WRITING_A_PROMPT_INPUT_FIELD="//textarea[@placeholder='Write your prompt here']"
    SUBMIT_BUTTON="//button[normalize-space()='Submit']"
    TRY_AGAIN_BUTTON="//button[normalize-space()='Try Again']"
    TRY_ACTIVITY_BACK_ARROW_BUTTON="//img[@class='wf_image back-btn false no-js-ArrowLeftDark']"
    CHOOSE_A_JOB_ROLE_INPUT_FIELD="//textarea[contains(@placeholder,'Enter your job role here')]"
    SECOND_RADION_BUTTON="//input[contains(@value,'B')]"
    CONTINUE_BUTTON="//button[normalize-space()='Continue']"
    SPEAKER_ICON="//div[@class='try-speaker-button-container'][1]"
    THIRD_AUDIO_OPTION="//input[@value='voice3']"
    FEEDBACK_SECTION="//div[@class='try-show-feedback-container']"
    GENERATE_AUDIO_BUTTON="//button[normalize-space()='Generate Audio']"
    AUDIO_PLAY_ICON="//img[@alt='interviewCoachPlayButton']"
    THMUPS_UP_BUTTON="//img[contains(@alt,'yes')]"
    THMUPS_DOWN_BUTTON="//img[contains(@alt,'no')]"
    FINISH_BUTTON="//button[normalize-space()='Finish']"
    TRY_OTHER_VOICES_BUTTON="//button[normalize-space()='Try other voices']"
    GENERATE_IMAGE_INPUT_FIELD="//textarea[@placeholder='Write your prompt here to generate image using AI']"
    EVALUATE_MY_PROMPT_BUTTON="//button[normalize-space()='Evaluate my prompt']"
    NEXT_ACTIVITY_ARROW_BUTTON="(//img[@alt='Next button'])[1]"

#    #profile name confirmationpopup
    VALIDATE_REVIEW_PROFILE_SECTION = "//h2[normalize-space()='Check your name for your certificate']"
    VALIDATE_NAME_CONTENT_CERTIFCATENAME_USERNAME = "//div[@class='certificate-name-display']"
    CONFIRM_AND_CONTINUE_CHECKBOX_BUTTON = "//span[@class='certificate-name-acknowledge__box']"
    CONFIRM_AND_CONTINUE_BUTTON = "(//button[normalize-space()='Confirm & Continue'])[1]"
    PERSONALISED_PREFERENCE_CLOSE_ICON="(//button[@class='plm__close'])[1]"
    # ------------------------------------------------------------------




