class BatchDetailsLocators:
    BATCH_MODE_COURSE="(//h4[normalize-space()='JobReady - Employability Skills'])[1]"
    VIEW_BATCH_BUTTON="(//div[@class='wf_link_button cohort-rediraction-btn'])[1]"
    BATCH_NAME="(//div[@class='batch-name-div'])[1]"
    COURSE_NAME="//h4[@class='h4 bold course-name']"
    COURSE_TIMELINE_SECTION="(//div[@class='timeline '])[1]"

    #######################################################################################################
    #GENERAL INFO
    GENERAL_INFO_TAB="//p[contains(text(),'General Info')]"
    ASSESSMENT_SCHEDULE_SECTION="//span[contains(text(),'Assessment Schedule')]"
    BATCH_ACTIVITY_SECTION="//span[contains(text(),'Batch Activity')]"
    ANNOUNCEMENTS_CHAT_ICON="(//img[contains(@alt,'member chat icon')])[1]"
    COMMUNITY_CHAT_ICON="(//img[contains(@alt,'member chat icon')])[2]"
    CHAT_INPUT_FIELD="//textarea[@id='text-chat-input']"
    CHAT_SEND_ICON="//img[@alt='send message']"
    BATCH_FACULTY_SECTION="//span[contains(text(),'Batch Faculty')]"
    FIRST_FACULTY_CHAT_ICON="(//div[contains(@class,'section_card_container')][.//*[normalize-space()='Faculty']]//img[@alt='message chat icon'])[1]"
    BATCH_REGIONAL_MANAGER_SECTION="(//span[normalize-space()='Batch Regional Manager'])[1]"
    FIRST_REGIONAL_MANAGER_CHAT_ICON="(//section[@data-testid='cohort-detail.cohort-member.list']//img[@alt='message chat icon'])[1]"
    #UPCOMING ACTIVITIES
    UPCOMING_ACTIVITIES_SECTION="//div[@id='sec-crd']//p[contains(@class,'upcoming-meetings')]"
    BATCH_MEMBERS_TAB="(//p[normalize-space()='Batch Members'])[1]"
    PROFILE_INFORMATION_SECTION="//h4[normalize-space()='Personal Information']"
    PROFILE_CHAT_ICON="//button[normalize-space()='Chat']"
    FIRST_STUDENT_CARD="(//div[@class='section_card_container cohort-member-card-container'])[1]"

