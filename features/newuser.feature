Feature: New_user
    @TRY_Activity
    Scenario: New user completes registration and validates home page after login
        Given the user opens the WSN application
        When the user clicks on "Continue with Email"
        And the user enters a valid email address manually
        And the user enters the OTP manually
        And the user completes the registration form
        And the user clicks on "Submit"
        Then the user should be registered successfully
        When the user clicks on the "Home" button
        Then the user should be navigated to the Home page
        And the user scroll down the screen and user should be able to see the "Explore things to do" section
        And the user should be able to see the "Programs & Courses" option
        And the user should be able to see the "My Career Advisor" option
        And the user should be able to see the "Personal Pitch Trainer" option
        And the user should be able to see the "Interview Coach" option
        And the user should be able to see the "Forums" option

    @TRY_Activity
    Scenario: User enrolls in the Dev Try Activity - Self Serve course and completes all required activities
        When the user lands on the "Programs & Courses" option
        Then user should be abl eto see the personalised preference popup and user clicks on the personalised preference close icon
        Then user lands on the "Programs & Courses" option
        Then the user scroll down the page and should be navigated to the Courses page
        And the user should be able to see the "Courses offered by wadhwani foundation" section
        And the user should be able to see the available courses
        And the user should be able to see the "Dev Try Activity - Self Serve" course
        And the user should be able to see the Dev Try Activity - Self Serve course image
        And the user should be able to see the Dev Try Activity - Self Serve course duration
        And the user should be able to see the course navigation button

        When the user clicks on the "Dev Try Activity - Self Serve" course
        Then the user should be navigated to the Dev Try Activity - Self Serve course page
        And the user should be able to see the "Dev Try Activity - Self Serve" course title
        And the user should be able to see the "Enroll Now" button
        And the user should be able to see the About this cousre section with course description, course duration, course language, number of lessons and number of assessments

        When the user clicks on the first "Enroll Now" button
        Then the enrollment confirmation popup should be displayed
        And the user should be able to see the "Start learning with your course" message
        And the user should be able to see the "Not now" button
        And the user should be able to see the second "Enroll Now" button

        When the user clicks on the second "Enroll Now" button
        Then the user should be successfully enrolled in the "Dev Try Activity - Self Serve" course
        And the enrollment success message should be displayed
        And the user should be able to see the "Successfully Enrolled!" message
        Then the user should be navigated to the course overview page
        And the user should be able to see the "Try Activity" section
        And the user should be able to see the lesson completion status
        And the user should be able to see the "DEV :: Try Activity 1" activity
        And the user should be able to see the "DEV :: Try Activity 2" activity
        And the user should be able to see the "DEV :: Try Activity 3" activity

    @TRY_Activity
    Scenario: User initiates the try activity consumption and validates the certificate name confirmation popup
        When the user clicks on the "DEV :: Try Activity 1" activity "Start" button
        Then the certificate profile name confirmation popup should be displayed
        And the user should be able to see the "check your name for your certificate" message
        And the user should be able to see the certificate profile name
        And the user should be able to see the "confirm and continue checkbox" button and clicks on the "confirm and continue checkbox" button
        And the user should be able to see the "Confirm & Continue" button 
        Then user lands on the course content screen and click on the "DEV :: Try Activity 1" activity "Start" button again

    @TRY_Activity
    Scenario: User completes the "DEV :: Try Activity 1" activity and navigates to the next activity
        Then user lands on the "DEV :: Try Activity 1" activity content screen
        Then user should be able to see the "Pick a random job role for me" option and "Let me enter my job role" option and user should be able to select any of the options
        Then user clicks on the 'Pick a random job role for me' option and clicks on the "next" button
        Then user clicks on the try writing a prompt input field and enters the "Create a checklist for daily quality checks of the new mobile phone model. Include specific testing categories such as functionality, UI/UX, performance, battery, connectivity (Wi-Fi, Bluetooth, and mobile network), camera, audio, touchscreen, security, and compatibility. List each testing step as a short bullet point." and clicks on the submit button
        Then wait for the response and user should be able to see the Feedback screen with the "Try Again" button
        When the user clicks on the "Try Again" button and then clicks on the try activity back arrow button
        Then user navigates back to the "DEV :: Try Activity 1" activity page and click on the "DEV :: Try Activity 1" resume button 
        Then user should be able to see the "Pick a random job role for me" option and "Let me enter my job role" option and user should be able to select any of the options
        Then user clicks on the "Let me enter my job role" option and clicks on the "next" button
        Then user clicks on the choose a job role input field and enters the "Qa Engineer" job role and clicks on the submit button
        Then user clicks on the try writing a prompt input field and enters this "Create a checklist for daily quality checks of the new mobile phone model. Include specific testing categories such as functionality, UI/UX, performance, battery, connectivity (Wi-Fi, Bluetooth, and mobile network), camera, audio, touchscreen, security, and compatibility. List each testing step as a short bullet point." and clicks on the submit button
        Then wait for the response and user should be able to see the Feedback screen with the "Try Again" button
        

    @TRY_Activity
    Scenario: User completes the "DEV :: Try Activity 2" activity and navigates to the next activity
        Then user clicks on the next activity arrow button
        Then the user should be navigated to the "DEV :: Try Activity 2" activity page and see the details
        Then user see the "Try using AI to generate audio content" page and with 3 radio button options
        Then user clicks on the sceond radio button option and clicks on the "continue" button
        And then user lands on the select audio voice screen with 4 audio options
        And the user should be able to see the speaker icon and radion button for each audio option and user should be able to click on the speaker icon of all 4 optionsand listen to the audio
        Then user selects third audio option and clicks on the "submit" button
        Then wait for the feedback and validates the feedback section 
        Then user should be able to see the "Generate Audio" button
        when the user clicks on the "Generate Audio" button and wait for the response and user should be able to see the generated audio section with play icon 
        And the user clicks on the play icon and listens to the generated audio
        Then user should be able to see the 2 option like one with thumps up option and another one with tmups down option
        Then user clicks on the thumps up option and wait for the response
        And then user will receive the Message popup with Tick mark and "Finish" button or else user will get "Try other voices" button
        Then if the user gets the "Finish" button, User should clicks on the "Finish" button or else if the user gets the "Try other voices" button, user should click on the "Try other voices" button and selects the first audio option and clicks on the "submit" button and wait for the response and user should be able to see the generated audio section with play icon and clicks on the play icon and listens to the generated audio and then user should be able to see the 2 option like one with thumps up option and another one with tmups down option and then user clicks on the thumps up option and wait for the response and then user will receive the Message popup with Tick mark and "Finish" button
        Then user clicks on the "Finish" button
        Then user will move to the "DEV :: Try Activity 3" activity page 
    
    @TRY_Activity
    Scenario: User completes the "DEV :: Try Activity 3" activity and navigates to the course content page
        When the user lands on the "DEV :: Try Activity 3" activity
        Then user should be able to see the "Try AI tool Generate image" section with input field
        Then user clicks on the generate image input field and enters this "Create a high-quality, realistic image based on the given scenario. Include all the requested people, objects, activities, and background details. Arrange everything naturally and neatly with accurate proportions, appropriate lighting, realistic colors, and a balanced composition. Follow all instructions carefully. Avoid unnecessary objects, text, labels, or distortions. Ensure the final image looks clear, professional, and visually appealing"
        And then clicks on the "Evaluate my prompt" button and wiat for the resposne
        Then user will get the feedback screen and clicks on the Try activity back arrow button and navigates back to the course content page
        Then user should be able to see the completed status for all 3 activities with green color tick mark



############################################### Bussiness Planner LTI course scenarios ########################################################
    @Business_planner
    Scenario: User validates Business Planner LTI course and completes all required activities

        Given the user opens the WSN application
        When the user clicks on "Continue with Email"
        And the user enters a valid email address manually
        And the user enters the OTP manually
        And the user completes the registration form
        And the user clicks on "Submit"
        Then the user should be registered successfully
        When the user clicks on the "Home" button
        Then the user should be navigated to the Home page
        And the user should be able to see the "Explore things to do" section
        And the user should be able to see the "Programs & Courses" option
        And the user should be able to see the "My Career Advisor" option
        And the user should be able to see the "Personal Pitch Trainer" option
        And the user should be able to see the "Interview Coach" option
        And the user should be able to see the "Forums" option

        When the user clicks on the "Programs & Courses" option
        Then the user should be navigated to the Courses page
        And the user should be able to see the "Courses offered by wadhwani foundation" section
        And the user should be able to see the available courses
        And the user should be able to see the "BusinessPlanner-LTI" course
        And the user should be able to see the BusinessPlanner-LTI course image
        And the user should be able to see the BusinessPlanner-LTI course duration
        And the user should be able to see the course navigation button

        When the user clicks on the "BusinessPlanner-LTI" course
        Then the user should be navigated to the BusinessPlanner-LTI course page
        And the user should be able to see the "BusinessPlanner-LTI" course title
        And the user should be able to see the "Enroll Now" button

        When the user clicks on the first "Enroll Now" button
        Then the enrollment confirmation popup should be displayed
        And the user should be able to see the "Start learning with your course" message
        And the user should be able to see the "Not now" button
        And the user should be able to see the second "Enroll Now" button

        When the user clicks on the second "Enroll Now" button
        Then the user should be successfully enrolled in the BusinessPlanner-LTI course
        And the enrollment success message should be displayed
        And the user should be able to see the "Successfully Enrolled!" message
        And the user should be able to see the course progress section
        And the user should be able to see the overall progress


        When the user clicks on the "Overview" tab
        Then the user should be navigated to the course overview page
        And the user should be able to see the BusinessPlanner-LTI course banner
        And the user should be able to see the "About this course" section
        And the user should be able to see the course description
        And the user should be able to see the course duration
        And the user should be able to see the course language
        And the user should be able to see the number of lessons
        And the user should be able to see the number of assessments


        When the user clicks on the "Course Content" tab
        Then the user should be navigated to the Course Content page
        And the user should be able to see the "BusinessPlanner1" section
        And the user should be able to see the lesson completion status
        And the user should be able to see the "BusinessPlanner1" activity
        And the user should be able to see the "BusinessPlanner2" activity
        And the user should be able to see the "Assessments" section
        And the user should be able to see the activity count
        And the user should be able to see the first "Start" button

        When the user clicks on the first "Start" button
        Then the certificate name confirmation popup should be displayed
        And the user should be able to see the "Review Your Certificate Name" message
        And the user should be able to see the certificate name
        And the user should be able to see the "Review Profile" button
        And the user should be able to see the "Confirm & Continue" button

        When the user clicks on the "Confirm & Continue" button
        Then the user should be navigated to the BusinessPlanner1 activity
        And the user should be able to see the BusinessPlanner1 activity page
        And the user should be able to see the activity progress
        And the user should be able to see the "Business Idea" question
        And the user should be able to see the instructions for the Business Idea question
        And the user should be able to see the answer field
        And the user should be able to see the "Continue" button

        When the user enters the required answer for the Business Idea question
        Then the answer should be entered successfully
        And the "Continue" button should be enabled

        When the user clicks on the "Continue" button
        Then the user should be able to proceed to the next required question
        And the next question should be displayed
        And the user should be able to see the required answer field
        And the user should be able to enter the required answer
        And the user should be able to continue to the next question

        When the user completes all the required questions in the BusinessPlanner1 activity
        Then all the required questions should be completed
        And all the required answers should be submitted successfully
        And the activity progress should be updated
        And the BusinessPlanner1 activity should be marked as completed
        And the user should be navigated back to the course content page
        Then the user should be able to see the completed status for the BusinessPlanner1 activity
        And the user should be able to see the "Result" button for the completed activity
        And the user should be able to see the "Start" button for the BusinessPlanner2 activity

@Business_planner       
Scenario: User completes the BusinessPlanner2 activity and navigates to the course content page
        When the user clicks on the second "Start" button
        Then the user should be navigated to the BusinessPlanner2 activity
        And the user should be able to see the BusinessPlanner2 activity page
        And the user should be able to see the activity progress
        And the user should be able to see the "Business Idea" question
        And the user should be able to see the instructions for the Business Idea question
        And the user should be able to see the answer field
        And the user should be able to see the "Continue" button
        And the user should be able to see the edit button
        And the user should able to see the popup message for the edit button
        And the user should be able to see the "cancel" button
        And the user should be able to see the "Yes, Edit" button
        And the user should be able to click on the "Yes, Edit" button
        And the user should be able to see the answer field for the Business Idea question
        And the user should be able to see the "save and re evaluate" button for the Business Idea question
        When the user enters the required answer for the Business Idea question
        Then the answer should be entered successfully
        And the "Continue" button should be enabled

        When the user clicks on the "Continue" button
        Then the user should be able to proceed to the next required question
        And the next question should be displayed
        And the user should be able to see the required answer field
        And the user should be able to enter the required answer
        And the user should be able to continue to the next question

        When the user completes all the required questions in the BusinessPlanner2 activity
        Then all the required questions should be completed
        And all the required answers should be submitted successfully
        And the activity progress should be updated
        And the BusinessPlanner2 activity should be marked as completed
        And the user should be navigated back to the course content page

        Then the user should be able to see the completed status for the BusinessPlanner2 activity
        And the user should be able to see the "Result" button for the completed activity
        And the user should be able to see the updated lesson completion status
        And the overall course progress should be updated


    @Business_planner
    Scenario: User validates BusinessPlanner 1 & 2 performance details
        When the user clicks on the Assessment back arrow button
        Then the user should be navigated to the Performance page
        Then the user should be able to see the Final Score
        And the user should be able to see the "Congratulations" section
        And the user should be able to see the certificate eligibility message
        And the user should be able to see the "Download Certificate" option and click on the "Download certificate" button
        And the user should be able to see the "Share certificate" option and click on the "share certificate" button and paste the link in new tab 
        And the user should be able to see the "Assessments" section and click on the "Assessments progress arrow" and should see the data in assessments popup and then click on the ASSESSMENTS_PROGRESS_ARROW_POPUP_CLOSE_BUTTON
        And the user should be able to see the "Earned Micorcertificates" card and click on the earned microcertificate button
        And the user should be able to see the "Earned Microcertifacate" details with download & share certificate buttons
        And the user should be able to download the "Microcertificate" and click on the "share certificate" button and paste it in new tab


        #######################   THINK LTI COURSE    #######################

Scenario:User validates Dev-Think LTI course,completes Think activities and assessment

    @think_lti
    Scenario: Register a new user for the Dev-Think LTI course
        Given the user opens the WSN application
        When the user clicks on "Continue with Email"
        And the user enters a valid email address manually
        And the user enters the OTP manually
        And the user completes the registration form
        And the user clicks on "Submit"
        Then the user should be registered successfully

    @think_lti
    Scenario: User lands on the Home page after login
        Given the user is successfully logged into the WSN application
        Then the user should be navigated to the Home page
        And the user should be able to see all 7 cards under "Explore things to do"
    @think_lti
    Scenario: Homepage Validation
        Then the user should be able to see the "Programs & Courses" card
        And the user should be able to see the "Jobs Connect" card
        And the user should be able to see the "My Career Advisor" card
        And the user should be able to see the "Personal Pitch Trainer" card
        And the user should be able to see the "Interview Coach" card
        And the user should be able to see the "Career Buddy" card
        And the user should be able to see the "Forums" card
        When the user clicks on the "Programs & Courses" card
        Then the user should be able to see the courses offered by Wadhwani Foundation
        When the user clicks on the "Dev-Think LTI-Open" course
        Then the user should be able to see the course overview page


    @think_lti
    Scenario: Course Overview Validation
        Then the user should be able to validate the course duration as "2 hours"
        And the user should be able to validate the course language as "English"
        And the user should be able to validate the course image
        And the user should be able to validate the "About this course" heading
        And the user should be able to validate the course content

    @think_lti
    Scenario: User enrolls in Dev-Think LTI course
        When the user clicks on the "Enroll Now" button
        Then the user should be able to see the "Enroll Now" popup
        And the user should be able to see the "Not now" button
        And the user should be able to see the "Enroll Now" button
        When the user clicks on the "Enroll Now" button in the popup
        Then the user should be successfully enrolled in the course
        When the user clicks on the "Course Content" tab
        Then the user should be able to see the "Dev think LTI" section
        When the user clicks on the "Start" button for the Dev think LTI activity
        Then the user should be able to see the Think Activity question

    @think_lti
    Scenario: User completes Think activities and Orientation
        When the user selects the correct answer for Think 1
        And the user clicks on the "Submit" button
        Then the user should be able to see the successful completion message
        And the user should be able to see the "Finish" button
        When the user clicks on the "Finish" button
        Then the user should be able to see the completed tick symbol for "think 1"
        And the user should be able to access "think 2"
        When the user answers the Think 2 question
        And the user clicks on the "Submit" button
        Then the user should be able to see the "Finish" button
        When the user clicks on the "Finish" button
        Then the user should be able to see the "Orientation" section
        When the user completes the Orientation PDF
        Then the user should be able to proceed to the Assessment section

    @think_lti
    Scenario: User completes the Dev-Think assessment
        When the user clicks on the "Attempt quiz" button
        Then the user should be able to start the assessment
        And the user should be able to see 5 questions

        When the user answers all 5 questions
        And the user clicks on the "Next" button for each question
        Then the user should be navigated to the next question
        And the user's answer should be saved

        When the user completes all 5 questions
        And the user clicks on the "Finish attempt" button
        Then the user should be able to see the quiz summary page
        And the user should be able to see the "Back" button
        And the user should be able to see the "Submit all and finish" button

        When the user clicks on the "Submit all and finish" button
        Then the user should be able to see the "Submit all your answers and finish?" popup
        And the user should be able to see the "Cancel" button
        And the user should be able to see the "Submit all and finish" button

        When the user clicks on the "Submit all and finish" button in the popup
        Then the user should be able to see the quiz score page
        And the user should be able to validate the total number of questions
        And the user should be able to validate the number of answered questions
        And the user should be able to validate the number of correct answers
        And the user should be able to validate the number of partially correct answers
        And the user should be able to validate the number of incorrect answers
        And the user should be able to validate the overall score

        When the user clicks on the "Finish review" button
        Then the user should be navigated back to the Assessment page


    @think_lti
    Scenario: User validates Dev-Think performance details
        When the user clicks on the Assessment back arrow button
        Then the user should be navigated to the Performance page
        Then the user should be able to see the Final Score
        And the user should be able to see the "Congratulations" section
        And the user should be able to see the certificate eligibility message
        And the user should be able to see the "Download Certificate" option and click on the "Download certificate" button
        And the user should be able to see the "Share certificate" option and click on the "share certificate" button and paste the link in new tab 
        And the user should be able to see the "Assessments" section and click on the "Assessments progress arrow" and should see the data in assessments popup and then click on the ASSESSMENTS_PROGRESS_ARROW_POPUP_CLOSE_BUTTON
        And the user should be able to see the "Earned Micorcertificates" card and click on the earned microcertificate button
        And the user should be able to see the "Earned Microcertifacate" details with download & share certificate buttons
        And the user should be able to download the "Microcertificate" and click on the "share certificate" button and paste it in new tab


    ########################## DO-LTI course scenarios #####################################
@DO_Lti    

    Scenario: New user completes registration and home page cards validations
        Given the user opens the WSN application
        When the user clicks on "Continue with Email"
        And the user enters a valid email address manually
        And the user enters the OTP manually
        And the user completes the registration form
        And the user clicks on "Submit"
        Then the user should be registered successfully
        When the user clicks on the "Home" button
        Then the user should be navigated to the Home page
        And the user scroll down the screen and user should be able to see the "Explore things to do" section
        And the user should be able to see the "Programs & Courses" option
        And the user should be able to see the "My Career Advisor" option
        And the user should be able to see the "Personal Pitch Trainer" option
        And the user should be able to see the "Interview Coach" option
        And the user should be able to see the "Forums" option
    

@DO_Lti
    Scenario: User enrolls in the Do- LTI_ QA course and completes all required activities
        When the user lands on the "Programs & Courses" option
        Then user should be abl eto see the personalised preference popup and user clicks on the personalised preference close icon
        Then user lands on the "Programs & Courses" option
        Then the user scroll down the page and should be navigated to the Courses page
        And the user should be able to see the "Courses offered by wadhwani foundation" section
        And the user should be able to see the available courses
        And the user should be able to see the "Do- LTI_ QA" course
        And the user should be able to see the Do- LTI_ QA course image
        And the user should be able to see the Do- LTI_ QA course duration
        And the user should be able to see the course navigation button

        When the user clicks on the "Do- LTI_ QA" course
        Then the user should be navigated to the Do- LTI_ QA course page
        And the user should be able to see the "Do- LTI_ QA" course title
        And the user should be able to see the "Enroll Now" button
        And the user should be able to see the About this cousre section with course description, course duration, course language, number of lessons and number of assessments

        When the user clicks on the first "Enroll Now" button
        Then the enrollment confirmation popup should be displayed
        And the user should be able to see the "Start learning with your course" message
        And the user should be able to see the "Not now" button
        And the user should be able to see the second "Enroll Now" button

        When the user clicks on the second "Enroll Now" button
        Then the user should be successfully enrolled in the "Dev Try Activity - Self Serve" course
        And the enrollment success message should be displayed
        And the user should be able to see the "Successfully Enrolled!" message
        Then the user should be navigated to the course overview page
        And the user should be able to see the "DO-LTI" section
        And the user should be able to see the lesson completion status
        And the user clicks on the "DO-LTI-Lesson" dropdown and expands the lesson 
        And the user should be able to see the "DO-LTI-1" activity
        And the user should be able to see the "DO-LTI-2" activity

    @DO_Lti
    Scenario: User initiates the DO-LTI consumption and validates the certificate name confirmation popup
        When the user clicks on the "DO-LTI-1" activity "Start" button
        Then the certificate profile name confirmation popup should be displayed
        And the user should be able to see the "check your name for your certificate" message
        And the user should be able to see the certificate profile name
        And the user should be able to see the "confirm and continue checkbox" button and clicks on the "confirm and continue checkbox" button
        And the user should be able to see the "Confirm & Continue" button 
        Then user lands on the course content screen and click on the "DO-LTI-1" activity "Start" button again

    @DO_Lti
    Scenario: Do-LTI-1 Activity consumption and validation of activity content, video/session, questions and result
        Then the user should be navigated to the Do-LTI-1 activity page
        And the user should be able to see the Do-LTI-1 activity content
        And the user should be able to see the Do-LTI-1 activity video/session
        And the user should be able to see the video controls
        And the user should be able to see the "Play the scenario" button
        And the user should be able to click on the "Play the scenario" button

        When the user clicks on the "Play the scenario" button
        Then the session/video should start playing
        And the user should be able to watch the session until completion
        And the user should be able to see the "Continue" button after completing the session

        When the user clicks on the "Continue" button
        Then the user should be navigated to the Do Activity questions with speaker icons
        And then user clicks on the all speaker icons and listens to the audio for all of them
        And the user should be able to see the activity question
        And the user should be able to see the available answer options
        And the user should be able to select and clicks on the third answer radio button
        And the user should be able to scroll up the screen inside iframe and see the "Submit" button completely
        And then user clicks on the submit button and wait for the response

        When the user clicks on the "Submit" button
        Then the answer should be submitted successfully
        And the user should be able to see the answer result/feedback
        And the user should be able to see the "Continue" button

        When the user clicks on the "Continue" button
        Then the user should be navigated to the next activity question screen with speaker icons for each question
        And then user clicks on the all speaker icons and listens to the audio for all of them
        And the user should be able to select and clicks on the first and third option checkboxes
        And the user should be able to scroll up the screen inside iframe and see the "Submit" button completely
        And the user should be able to click on the "Submit" button and wait for the response

        When the user clicks on the "Submit" button
        Then the answer should be submitted successfully
        And the user should be able to see the answer result/feedback
        And the user should be able to see the "Continue" button
        And the user should be able to click on the "Continue" button

        When the user clicks on the "Continue" button
        Then the user should be navigated to the next activity question screen with speaker icons for each question
        And then user clicks on the all speaker icons and listens to the audio for all of them
        And the user should be able to select and clicks on the second option radio button
        And the user should be able to scroll up the screen inside iframe and see the "Submit" button completely
        And the user should be able to click on the "Submit" button and wait for the response
    
        When the user clicks on the "Submit" button
        Then the answer should be submitted successfully
        And the user should be able to see the answer result/feedback
        And the user should be able to see the "Continue" button
        And the user should be able to click on the "Continue" button

        When the user clicks on the "Continue" button
        Then the user should be navigated to the Do Activity all 3 questions completion screen
        And the user should be able to see that all 3 questions are completed
        And the user should be able to see the activity result
        And the user should be able to see the score/result summary
        And the user should be able to see the "Next" button
        And then user validates the activity1 card , activity2 card and activity3 card

        When the user clicks on the "Next" button
        Then the user should be navigated to the next step/activity

@DO_Lti
Scenario: Do-LTI-2 Activity consumption and validation of activity content, video/session, questions and result

        When the user navigated to the Do-LTI-2 activity page
        And the user should be able to see the Do-LTI-2 activity content
        And the user should be able to see the Do-LTI-2 activity video/session
        And the user should be able to see the video controls
        And the user should be able to see the "Play the scenario" button
        And the user should be able to click on the "Play the scenario" button

        When the user clicks on the "Play the scenario" button
        Then the session/video should start playing
        And the user should be able to watch the session until completion
        And the user should be able to see the "Continue" button after completing the session

        When the user clicks on the "Continue" button
        Then the user should be navigated to the Do Activity questions with speaker icons
        And then user clicks on the all speaker icons and listens to the audio for all of them
        And the user should be able to see the activity question
        And the user should be able to see the available answer options
        And the user should be able to select and clicks on the second answer radio button
        And the user should be able to scroll up the screen inside iframe and see the "Submit" button completely
        And then user clicks on the submit button and wait for the response
        Then user should be able to see the "Try Again" CTA button
        When the user clicks on the "Try Again" button
        Then the user should be able to see the activity question again
        And the user should be able to select and clicks on the third answer radio button
        And the user should be able to scroll up the screen inside iframe and see the "Submit" button completely
        And then user clicks on the submit button and wait for the response

        When the user clicks on the "Submit" button
        Then the answer should be submitted successfully
        And the user should be able to see the answer result/feedback
        And the user should be able to see the "Continue" button

        When the user clicks on the "Continue" button
        Then the user should be navigated to the next activity question screen with speaker icons for each question
        And then user clicks on the all speaker icons and listens to the audio for all of them
        And the user should be able to select and clicks on the first and fourth option checkboxes
        And the user should be able to scroll up the screen inside iframe and see the "Submit" button completely
        And the user should be able to click on the "Submit" button and wait for the response

        When the user clicks on the "Submit" button
        Then the answer should be submitted successfully
        And the user should be able to see the answer result/feedback
        And the user should be able to see the "Continue" button
        And the user should be able to click on the "Continue" button

        When the user clicks on the "Continue" button
        Then the user should be navigated to the next activity question screen with speaker icons for each question
        And then user clicks on the all speaker icons and listens to the audio for all of them
        And the user should be able to select and clicks on the second option radio button
        And the user should be able to scroll up the screen inside iframe and see the "Submit" button completely
        And the user should be able to click on the "Submit" button and wait for the response
    
        When the user clicks on the "Submit" button
        Then the answer should be submitted successfully
        And the user should be able to see the answer result/feedback
        And the user should be able to see the "Continue" button
        And the user should be able to click on the "Continue" button

        When the user clicks on the "Continue" button
        Then the user should be navigated to the Do Activity all 3 questions completion screen
        And the user should be able to see that all 3 questions are completed
        And the user should be able to see the activity result
        And the user should be able to see the score/result summary
        And the user should be able to see the "Next" button
          And then user validates the activity1 card , activity2 card and activity3 card

        When the user clicks on the "Back navigation arrow" button
        Then the user should be navigated to the course content page



############################### Collaborate LTI course scenarios #####################################

@Collaborate_Lti
 Scenario: Create a new student account
    Given the user opens the WSN application
    When the user clicks on "Continue with Email"
    And the user enters a valid email address manually
    And the user enters the OTP manually
    And the user completes the registration form
    And the user clicks on "Submit"
    Then the user should be registered successfully
    And the user should reach the application

@Collaborate_Lti
Scenario: Enroll with collaborate-lti batch key and validate home screen feature cards
    Given user on Home page
    When the user clicks on the accounts icon and then navigates to the "Join a batch" section 
    And then enter this batch key "TEST-26012-71F1" in input field and clicks on Enroll button 
    And then refresh the screen 
    Then user will lands on the home screen
    And the user scroll down the screen and user should be able to see the "Explore things to do" section
    And the user should be able to see the "Programs & Courses" option
    And the user should be able to see the "My Career Advisor" option
    And the user should be able to see the "Personal Pitch Trainer" option
    And the user should be able to see the "Interview Coach" option
    And the user should be able to see the "Forums" option
    

@Collaborate_Lti
Scenario: User opens the Dev "Collaborate with Assessments" course from programs & courses section
        When the user clicks and lands on the "Programs & Courses" option
        Then user go to "in progress" courses section and click on the ""Collaborate with Assessments" course card
        Then the user should be navigated to the course content page

@Collaborate_Lti
Scenario: Vocational popup completion
    When the user navigates to the course content page
    Then user should be able to see the "vocational" popup
    Then user be able to see the Trade/Vocational course dynamic dropdown with input field
    Then user clicks on the vocational input field and enters the "computer" text and see the suggested list
    Then user selects the first option from the suggested list
    Then user clicks on the months dropdown and selects the first month from the list
    Then user clicks on the year dropdown and selects the first year from the list

@Collaborate_Lti
Scenario: Collaborate course overview validations
    When the user navigates to the course content page
    Then user should be able to see "i" icon next to the course name and clicks on the "i" icon
    Then user should be able to see the "overview" popup on clicking on "i" icon
    And on "overview" popup , user should be able to see the course description , course image, course duration , course language, course lessons , course assessments and validate all of these
    And then user clicks on the "overview" popup close icon
    Then user should be able to see the "course overview" section and validates this section
    Then user should be able to see the "collaborate" module with expand mode and validates it
    And then user should be able to see the "collaborate" lesson and validates it
    And then user user able to see the "collaborate" activity with start button
    Then user clicks on the collaborate start button   

@Collaborate_Lti
Scenario: User validates the certificate name confirmation popup
        When the user clicks on the "collaborate activity" start button
        Then the certificate profile name confirmation popup should be displayed
        And the user should be able to see the "check your name for your certificate" message
        And the user should be able to see the certificate profile name
        And the user should be able to see the "confirm and continue checkbox" button and clicks on the "confirm and continue checkbox" button
        And the user should be able to see the "Confirm & Continue" button 
        Then user lands on the course content screen and click on the collaborate start button again

@Collaborate_Lti
Scenario: User initiates the collaborate activity consumption

       When the user click on the "collaborate activity" start button
       Then user lands on the collaborate activity content screen with start button
       Then user should be able collaborate activity start button and clicks on the collaborate second start button
       Then user able to see the collaborate activities screen with Pair Activity card , Group Role Play card , Group Case Study cards and validates all of them
       Then user clicks on the pair Activity card - view activity arrow and waits for the screen to load

@Collaborate_Lti
Scenario: Collaborate - Pair Activity validations
      When the user lands on the pair Activity content section
      Then user able to see the "Participants" sections and validates the section
      Then user see the "Background information" section and validates the section
      Then user see and clicks on the "Background Information" speaker icon and listens to the audio
      Then user scrolldown the iframe screen and see the "Activity Instruction" section and validates the section
      Then user see and clicks on the "Activity Instruction" speaker icon and lsistens to the audio
      Then clicks on the "Reflect on the activity" card and wait for the response
      Then user should be able to see the lesson-concepts chip card and user clicks on the third chip card
      Then user will get the opened ended question with input field
      Then user clicks on the input field and enter this "I used clarifying doubts when I asked questions to better understand instructions or clear up any confusion during the activity" and clicks on the submit button
      Then wait for the response and see the score and feedback section
      Then user clicks on the Collaborate Activities back arrow button 
      Then user lands on the collaborate activities screen
      Then user user clicks on the Group Role Play card - view activity arrow and wait for the screen to load

@Collaborate_Lti
Scenario: Collaborate - Group Role play card validations
    When the user lands on the Group Role play content section
    Then user able to see the "Participants" sections and validates the section
    Then user see the "Background information" section and validates the section
    Then user see and clicks on the "Background Information" speaker icon and listens to the audio
    Then user scrolldown the iframe screen and see the "Activity Instruction" section and validates the section
    Then user see and clicks on the "Activity Instruction" speaker icon and lsistens to the audio
    Then clicks on the "Reflect on the activity" card and wait for the response
    Then user should be able to see the role-play chip card and user clicks on the first chip card
    Then user should get the concept chips and clicks on the first concept chip card
    Then wait for the question load with input field
    Then user clicks on the concept input field and enters this "During the activity, I applied this concept by staying fully focused on the other person and the conversation. I paid attention to what they were saying, responded thoughtfully, and made sure they felt heard and understood. This helped me understand their needs better, avoid misunderstandings, and build trust. As a result, the conversation was smoother and we reached a clear outcome together." and clicks on the submit button
    Then wait for the response and see the score and feedback section
    Then user clicks on the Collaborate Activities back arrow button 
    Then user lands on the collaborate activities screen
    Then user user clicks on the Group Case Study card - view activity arrow and wait for the screen to load

@Collaborate_Lti
Scenario: Collaborate Group case study card validations
    When the user lands on the Group Case Study content section
    Then user see the "Case Study" section and validates the section
    Then user see and clicks on the "Case Study" speaker icon and listens to the audio
    Then user see the "Questions for discussion" section and validates the section
    Then user see and clicks on the "Questions for discussion" speaker icon and listens to the audio
    Then clicks on the "Reflect on the activity" card and wait for the response
    Then user will get the student number chips card and user should click on the third student number chip card
    Then user will get questions with input field and user clicks on the input field and enters this "They listened carefully, asked questions to clarify anything they did not understand, and repeated the key points back to confirm they had understood correctly. When a mistake happened, they accepted it, apologised, and corrected it by following the right instructions. This showed active listening, responsibility, and good communication, which helped avoid further errors and built trust with the team" and clicks on the submit button and repeat this until we ge the feedback screen
    Then user able to see the score and feedback section
    Then user clicks on the Collaborate Activities back arrow button 
    Then user lands on the collaborate activities screen
    Then user clicks on the collaborate back arrow button and lands on the course content screen 



    # ==================================================================
    # Negative scenarios

    @negative
    Scenario: An invalid job key is rejected on "Join a batch"
        Given the user is signed in to the WSN application
        When the user clicks on accounts menu
        And the user clicks on "join a batch"
        And the user enters the job code "INVALID-0000-XXXX"
        And the user clicks on "Enroll"
        Then the batch enrollment should be rejected

    @negative
    Scenario: An expired/already-used job key is rejected on "Join a batch"
        Given the user is signed in to the WSN application
        When the user clicks on accounts menu
        And the user clicks on "join a batch"
        And the user enters the job code "TEST-0000-0000"
        And the user clicks on "Enroll"
        Then the batch enrollment should be rejected

    @negative
    Scenario: "Join a batch" cannot be submitted without a job key
        Given the user is signed in to the WSN application
        When the user clicks on accounts menu
        And the user clicks on "join a batch"
        And the user leaves the job code field empty
        Then the "Enroll" button should be disabled

    @negative
    Scenario Outline: A new user cannot continue with an invalid email address
        Given the user opens the WSN application
        When the user clicks on "Continue with Email"
        And the user enters the email address "<email>"
        And the user submits the email address
        Then the email address should be rejected
        And the user should not reach the OTP screen

        Examples: Invalid email addresses
            | email                 |
            | newuser               |
            | newuser@              |
            | newuser@domain        |
            | @domain.com           |
            | newuser@@domain.com   |

##################################### behave features/newuser.feature --tags=@negative --tags=~@known_defect
        @known_defect
        Examples: Invalid email addresses the app currently accepts
            | email                 |
            | newuser@domain..com   |

    @negative
    Scenario: A new user cannot continue with an empty email address
        Given the user opens the WSN application
        When the user clicks on "Continue with Email"
        And the user leaves the email address field empty
        Then the "Next" button should be disabled
        And the user should not reach the OTP screen

    @negative @manual
    Scenario Outline: A new user cannot verify an incorrect OTP
        Given the user opens the WSN application
        When the user clicks on "Continue with Email"
        And the user enters a valid email address manually
        And the user enters the OTP "<otp>"
        And the user submits the OTP
        Then the OTP should be rejected

        Examples: Incorrect OTPs
            | otp    |
            | 000000 |
            | 123456 |

    @negative @manual
    Scenario: A new user cannot register when the passwords do not match
        Given the user opens the WSN application
        When the user clicks on "Continue with Email"
        And the user enters a valid email address manually
        And the user enters the OTP manually
        And the user enters the password "Demo@999" and the confirm password "Demo@111"
        Then the password should be rejected
        And the user should remain on the password step

    @negative @manual
    Scenario Outline: A new user cannot register with a password that fails the policy
        Given the user opens the WSN application
        When the user clicks on "Continue with Email"
        And the user enters a valid email address manually
        And the user enters the OTP manually
        And the user enters the password "<password>" and the confirm password "<password>"
        Then the password should be rejected
        And the user should remain on the password step

        Examples: Passwords that break the policy
            | password |
            | demo     |
            | demo999  |
            | Demo999  |
 

    @negative @manual
    Scenario: A new user cannot submit the registration form without accepting the terms
        Given the user opens the WSN application
        When the user clicks on "Continue with Email"
        And the user enters a valid email address manually
        And the user enters the OTP manually
        And the user completes the registration form without accepting the terms and conditions
        Then the registration form should not be submitted

    @negative @manual
    Scenario: A new user cannot submit the registration form without the first name
        Given the user opens the WSN application
        When the user clicks on "Continue with Email"
        And the user enters a valid email address manually
        And the user enters the OTP manually
        And the user completes the registration form without entering the first name
        Then the registration form should not be submitted

    @negative @manual
    Scenario: A new user cannot submit the registration form without selecting a city
        Given the user opens the WSN application
        When the user clicks on "Continue with Email"
        And the user enters a valid email address manually
        And the user enters the OTP manually
        And the user completes the registration form without selecting the city
        Then the registration form should not be submitted
