class StudentAIPlanBuilderLocators:
    USER_NAME_ON_WELCOME_SECTION = "//h2[starts-with(normalize-space(),'Hi ') and contains(normalize-space(),'build your career plan')]"
    AI_PLAN_BUILDER_CARD = "//div[@data-testid='home.goal-plan.card.entry']"
    EXPLORING_CTA = "//button[@data-testid='home.goal-plan.card.entry.starter.career_path']"
    AI_COLLEGE_OPTION="(//button[normalize-space()='In college or training'])[1]"
    AI_COLLEGE_SUBJECT_OPTION="//button[normalize-space()='Computers']"
    GENIE_AI_PLAN_BUILDER_BACK_NAVIGATION_ARROW = "(//button[@aria-label='Back'])[1]"
    AI_INPUT_FIELD="//textarea[@placeholder='Type your response here…']"
    AI_INPUT_FIELD_SEND_ARROW="//button[@aria-label='Send']"
    AI_PLAN_RESUME_BUTTON="(//button[normalize-space()='Resume'])[1]"
    AI_PLAN_DELETE_MENU="(//*[name()='svg'][@class='lucide lucide-ellipsis-vertical size-6'])[1]"
    AI_PLAN_BUILDER_DELETE_BUTTON="//div[@data-testid='home.goal-plan.card.progress.menu.delete']"
    DELETE_PLAN_CONFIRM_BUTTON="(//button[normalize-space()='Delete Plan'])[1]"
    GENIE_AI_PLAN_BUILDER_POPUP="//div[@data-testid='screen.goal-chat.intro']"
    NEXT_BUTTON="//div[@data-testid='screen.goal-chat.intro']//button[normalize-space()='Next']"
    START_BUTTON="//div[@data-testid='screen.goal-chat.intro']//button[normalize-space()='Start']"
    JOBS_CONNECT_SECTION="//section[@data-testid='screen.new-student-dashboard.jobs-locked']"
    AI_PLAN_BUILDER_4_OPTIONS_SCREEN="//section[@data-testid='home.goal-plan.card.entry']"
    ############## QUICK CHAT #########################
    QUICK_CHAT_ARROW="(//button[@aria-label='Open history'])[1]"
    FIRST_PREVIOUS_CHAT="//button[.//span[normalize-space()='Exploring']]"
    
    ################GENIE AI PLAN BUILDER BOTTOM CARD #########################
    GENIE_AI_PLAN_BUILDER_BOTTOM_CARD = "//form[@role='search']"
    GENIE_AI_PLAN_BUILDER_INPUT_FIELD = "(//input[@placeholder='How can I help you today?'])[1]"
    GENIE_AI_PLAN_BUILDER_SEND_ARROW = "(//button[@aria-label='Send'])[1]"
    GENIE_AI_BACK_ARROW = "(//button[@aria-label='Back'])[1]"

