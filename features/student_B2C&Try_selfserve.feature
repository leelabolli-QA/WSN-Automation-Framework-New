Feature: B2C&Try Self-serve Management
@Setup
Scenario: Create a new student account
    Given the user opens the WSN application
    When the user clicks on "Continue with Email"
    And the user enters a valid email address manually
    And the user enters the OTP manually
    And the user completes the registration form
    And the user clicks on "Submit"
    Then the user should be registered successfully
    And the user should reach the application

@Setup
Scenario: Click on the courses&programs card and setup the preferences from the "personalise your learning" popup
    Given the user is on the home page
    When the user opens the "Courses & Programs" card
    Then the "Personalise Your Learning" popup should be displayed
    And the B2C user should be able to see the 3 course categories with courses count and radio buttons
    And then user should be able to click on the first course category to view the courses within each category
    Then user clicks on the back arrow button and redirects to the course categories list popup
    Then user selects the second course category to view the courses within that category
    Then user clicks on the back arrow button and redirects to the course categories list popup
    Then user clicks on the "Personalise Your Learning" popup close button
    Then user lands on the programs & courses  details screen and then user clicks on the "Personalise Your Learning" button
    Then user click on the first course category to view the courses within that category and selects the "vocational student"level from list as preference
    And the user clicks on "Submit" button in the popup
    Then user validates the "personalising your learning" popup
    Then user should land on the programs & courses details screen
    Then user validates the "Programs & Courses recommended based on preferences" section
    Then user validates the programs & courses listed under the "Programs & Courses recommended based on preferences" section
    Then user validates the your preferences are correctly applied in the "Programs & Courses recommended based on preferences" section

#Scenario: Validate the language selection functionality in courses&programs details screen
    #Given the user is on the courses&programs details screen
    #When the user clicks on the language dropdown
    #Then the user should see the available languages in the sequence like "English", "Spanish", etc.
    #And the user selects a language from the dropdown
    #Then the user validates that the courses and programs are displayed in the selected language
    #Then user  clicks on the scroll bar arrow to view more courses and programs
    #And the user selects back the English language
    #Then the user validates that the courses and programs are displayed in English

Scenario: Validate the preferences modification functionality in courses&programs details screen
    Given the user is on the courses&programs details screen
    Then user clicks on the "course preferences" dropdwon and selcts the second option from the dropdown list 
    Then user click on the"level preferences" dropdown and selects the desired second level from the list
    Then user validates the respective courses and programs listed under the "Programs & Courses recommended based on preferences" section
    Then user clicks on the "next slide" arrow to view more courses and programs
    Then user selects back the original course and level preferences to reset the filters
    Then user validates that the courses and programs are displayed based on the original preferences

############################## TRY_Self serve ###############################

@TrySelfServe-ProgramAndCourseEnrollment
Scenario: Validate the Try self serve program and course enrolment functionality
    Given the user is on the courses&programs details screen
    When the user selects the "test-program testing1" program from list and click on it
    Then the user should be navigated to the "test-program testing1" program details page and click on the "Enroll" button
    And then user clicks on the "confirm" button in the confirm enrolment popup
    And user lands on the program overview tab/page and then user clicks on the program progress tab/page
    Then user validates the program progress details are displayed correctly
    Then uer scroll up the screen if required to see available open courses with enroll now button in program progress tab/page
    Then user clicks on the "Enroll Now" button for the available first open course in the program progress tab/page
    Then user lands on the course details page with "Enroll Now" button and clicks on the "Enroll Now" button
    And then user clicks on the "Enroll Now" button on Start learning with your course popup
    Then user should be able to see "Successfully Enrolled!" message on the screen

@TrySelfServe-CourseLearning
Scenario: Validate the Try self serve course learning functionality
    Given the user has successfully enrolled in a course
    And then user lands on the course details screen with all modules listed
    Then user scroll down the left side panel and selects the "Try Activity Oct14" module and clicks on the module + icon
    And then user clicks on the first lesson from the list
    Then user validates that the lesson content is displayed correctly
    Then user selects the first activity from the list to start learning and click on the strat button of first activity
    Then user validates the "Review Your Certificate Name" popup and clicks on the "Confirm & Continue" button
    Then user clicks on the button of the first activity to start learning
    Then user validates that the first activity content is displayed correctly
    Then user should validates the "Choose your preferred job category" section with jobs categories
    And then user able to scroll up the screen and see 8 different job categories listed on the screen and "select a random job role for me" CTA button
    Then user clicks on the "select a random job role for me" CTA button and validates the random job role is displayed correctly
    #Then user should be able to see the speaking person name and speaker icon in job role section
    #Then user clicks on the speaker icon in the job role section and validates that the audio is played correctly
    #Then user scroll down the screen to see "this situation" section and validates its content is displayed correctly
    #Then user clicks on the speaker icon in the "this situation" section and validates that the audio is played correctly
    #Then user scroll down the screen to see the "your goal" section and validates its content is displayed correctly
    #Then user clicks on the speaker icon in the "your goal" section and validates that the audio is played correctly
    Then user scroll down the screen to see the "Begin conversation" CTA button if scrolling is required and clicks on the "Begin conversation" button
    Then user validates that the conversation interface is displayed correctly

@TrySelfServe-RandomJobRole-ConversationInterface
Scenario: Validate the conversation interface functionality after starting a conversation
    Given the user has clicked on the "Begin conversation" button
    Then user validates that the conversation interface is displayed correctly
    #Then user should see scenario title and "this situation" and "your goal" sections in the left panel of the conversation interface with down dropdowns
    #Then user clicks on the down dropdown of "this situation" section and validates its content is displayed correctly
    #Then user clicks on the down dropdown of "your goal" section and validates its content is displayed correctly
    Then user should see the conversation messages area in the right panel of the conversation interface
    Then user should be able to see the speaker name with his/her designation and speaker iocn
    Then user clicks on the speaker icon and validates that the audio is played with correct voice. If the speaker name is female, the voice should be female, and if the speaker name is male, the voice should be male.
    Then user scroll down the conversation section using scrollbar and should see the input area to type messages in the conversation interface and recording mic icon and send button with "5 inputs left" helping text
    Then user should be able to click on the input area and type a message timed in this order "Testing1", "Testing2", "Testing3", "Testing4", "Testing5" in the input area and send it successfully
    And then user should wait for the responsive next question after sending each message
    Then user should be able to see the sent messages following with next question after sending each message
    Then user should see the speaker name with his/her designation and speaker icon for each responsive question
    Then user should see the audio played with correct voice for each responsive question when clicking on the speaker icon
    Then user should see the "5 inputs left" helping text updated correctly after sending each message
    Then user should see the "4 inputs left" helping text updated correctly after sending the first message
    Then user should see the "3 inputs left" helping text updated correctly after sending the second message
    Then user should see the "2 inputs left" helping text updated correctly after sending the third message
    Then user should see the "1 input left" helping text updated correctly after sending the fourth message
    And then after submitting last message, screen will get load with "your response submitted...."message and then "analysing your answer..." message then score screen will appear
    Then user should see the score screen displayed correctly with the evaluated score and feedback for the submitted responses

@TrySelfServe-RandomJobRole-ScoreScreen
Scenario: Validate the score screen and related functionalities after submitting responses
    Given user on the score screen
    Then user should see the score with round circle,scoring keywith dropdown and on clicking on the dropdown, the detailed scoring criteria should be displayed correctly
    Then user should see the "View chat" CTA button and on clicking on the "View chat" button
    Then user should be able to view the chat conversation correctly and then close the chat view successfully on clicking the "View chat"close icon
    Then user should see the "Try again" CTA button and "Try new scenario" CTA button
    And then user clicks on the "Try new scenario" CTA button, the user should be able to navigates to the choose your preferred scenario page successfully
    
   
@TrySelfServe-TryNewScenario
Scenario: Validate the "Try new scenario" functionality from the score screen
    Given user on the score screen
    Then user should see the "Try new scenario" CTA button
    And then user clicks on the "Try new scenario" CTA button, the user should be able to navigates to the choose your preferred scenario page successfully
    Then user select and clicks on the "Beauty and Wellness" job category from the list
    And user should be able to see the "Creating your scenario" loading screen for few seconds
    Then user should be navigated to the Begin conversation interface for the selected job category - job role(your role) & scenario details
    And user should be able to see the role from this list "("Assistant Beauty Therapist" , "Nail Technician" , "Manager ‚Äì Beauty and Wellness Centre" , "Hairdresser and Stylist", "Spa Assistant")"
    #Then user should be able to see the speaking person name and speaker icon in job role section
    #Then user clicks on the speaker icon in the job role section and validates that the audio is played correctly
    #Then user scroll down the screen to see "this situation" section and validates its content is displayed correctly
    #Then user clicks on the speaker icon in the "this situation" section and validates that the audio is played correctly
    #Then user scroll down the screen to see the "your goal" section and validates its content is displayed correctly
    #Then user clicks on the speaker icon in the "your goal" section and validates that the audio is played correctly
    Then user scroll down the screen to see the "Begin conversation" CTA button if scrolling is required and clicks on the "Begin conversation" button
    Then user validates that the conversation interface is displayed correctly

@TrySelfServe-TryNewScenario-ConversationInterface
Scenario: Validate the "Try new scenario" conversation interface functionality after starting a conversation
    Given the user has clicked on the "Begin conversation" button
    Then user validates that the conversation interface is displayed correctly
    #Then user should see scenario title and "this situation" and "your goal" sections in the left panel of the conversation interface with down dropdowns
    #Then user clicks on the down dropdown of "this situation" section and validates its content is displayed correctly
    #Then user clicks on the down dropdown of "your goal" section and validates its content is displayed correctly
    Then user should see the conversation messages area in the right panel of the conversation interface
    Then user should be able to see the speaker name with his/her designation and speaker iocn
    Then user clicks on the speaker icon and validates that the audio is played with correct voice. If the speaker name is female, the voice should be female, and if the speaker name is male, the voice should be male.
    Then user scroll down the conversation section using scrollbar and should see the input area to type messages in the conversation interface and recording mic icon and send button with "5 inputs left" helping text
    Then user should be able to click on the input area and type a message timed in this order "Testing1", "Testing2", "Testing3", "Testing4", "Testing5" in the input area and send it successfully
    And then user should wait for the responsive next question after sending each message
    Then user should be able to see the sent messages following with next question after sending each message
    Then user should see the speaker name with his/her designation and speaker icon for each responsive question
    Then user should see the audio played with correct voice for each responsive question when clicking on the speaker icon
    Then user should see the "5 inputs left" helping text updated correctly after sending each message
    Then user should see the "4 inputs left" helping text updated correctly after sending the first message
    Then user should see the "3 inputs left" helping text updated correctly after sending the second message
    Then user should see the "2 inputs left" helping text updated correctly after sending the third message
    Then user should see the "1 input left" helping text updated correctly after sending the fourth message
    And then after submitting last message, screen will get load with "your response submitted...."message and then "analysing your answer..." message then score screen will appear
    Then user should see the score screen displayed correctly with the evaluated score and feedback for the submitted responses

@TrySelfServe-TryNewScenario-ScoreScreen
Scenario: Validate the "Try new scenario" score screen and related functionalities after submitting responses
    Given user on the score screen
    Then user should see the score with round circle,scoring keywith dropdown and on clicking on the dropdown, the detailed scoring criteria should be displayed correctly
    Then user should see the "View chat" CTA button and on clicking on the "View chat" button
    Then user should be able to view the chat conversation correctly and then close the chat view successfully on clicking the "View chat"close icon
    Then user should see the "Try again" CTA button and "Try new scenario" CTA button


@TrySelfServe-TryAgain-ConversationInterface
Scenario: Validate the "Try again" functionality after clicking the "Try again" CTA button on the score screen
    Given user on the score screen
    And then user clicks on the "Try again" CTA button, the user should be able to navigates to the conversation interface successfully
    Then user should be able to see the score screen after submitting the repeated 5 inputs successfully
    Then user should see the "Try again" CTA button
    And then user clicks onthe "Try again" CTA button, the user should be able to restart the conversation successfully and repeat the same 5 inputs submission steps
    Then user should be able to see the score screen after submitting the repeated 5 inputs successfully





    