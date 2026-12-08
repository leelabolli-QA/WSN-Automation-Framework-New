class StudentAIPlanBuilderLocators:
    WELCOME_SECTION = "(//span[normalize-space()='Wadhwani Skilling.AI'])"
    USER_NAME_ON_WELCOME_SECTION = "//h2[normalize-space()='Hi Leela, what do you want to achieve?']"
    AI_PLAN_BUILDER_CARD = "//div[@data-testid='home.goal-plan.card.entry']"
    EXPLORE_CAREERS_OPTIONS_CTA = "(//button[@title='Explore roles matching your strengths, interests & market demand.'])[1]"
    AI_COLLEGE_OPTION="(//button[normalize-space()='In college or training'])[1]"
    AI_COLLEGE_SUBJECT_OPTION="//button[normalize-space()='Computers']"
    GENIE_AI_PLAN_BUILDER_BACK_NAVIGATION_ARROW = "(//button[@aria-label='Back'])[1]"
    AI_INPUT_FIELD="//textarea[@placeholder='Type your response here…']"
    AI_INPUT_FIELD_SEND_ARROW="//button[@aria-label='Send']"
    AI_PLAN_RESUME_BUTTON="(//button[normalize-space()='Resume'])[1]"
    AI_PLAN_DELETE_MENU="(//*[name()='svg'][@class='lucide lucide-ellipsis-vertical size-6'])[1]"
    AI_PLAN_BUILDER_DELETE_BUTTON="//div[@data-testid='home.goal-plan.card.progress.menu.delete']"
    DELETE_PLAN_CONFIRM_BUTTON="(//button[normalize-space()='Delete Plan'])[1]"

    ############## QUICK CHAT #########################
    QUICK_CHAT_ARROW="(//button[@aria-label='Open history'])[1]"
    FIRST_PREVIOUS_CHAT="//ul[@data-testid='screen.ai-chat.history.goals.list']//button[@type='button']"

    ################GENIE AI PLAN BUILDER BOTTOM CARD #########################
    GENIE_AI_PLAN_BUILDER_BOTTOM_CARD = "//form[@role='search']"
    GENIE_AI_PLAN_BUILDER_INPUT_FIELD = "(//input[@placeholder='How can I help you today?'])[1]"
    GENIE_AI_PLAN_BUILDER_SEND_ARROW = "(//button[@aria-label='Send'])[1]"
    GENIE_AI_BACK_ARROW = "(//button[@aria-label='Back'])[1]"

