 Feature: AI Plan Builder validation
Scenario: Create a new user
    Given the user opens the WSN application
    When the user clicks on "Continue with Email"
    And the user enters a valid email address manually
    And the user enters the OTP manually
    And the user completes the registration form
    And the user clicks on "Submit"
    Then the user should be registered successfully
    And the user should reach the application

Scenario: AI Plan Builder validation at Home screen
    Given user on Home page
    #Then user should be able to see the "Welcome to Wadhwani Skilling.AI" section 
    #And the user should be able to see the "AI Plan Builder" card on the home page
    And the user validates the user name on the welcome section
    And the user should be able to see the "Jobs Connect" section with disable section and validates this jobs connect section
    And then user should be see and validates the "Exploring" , "Building skills" ,"Getting ready" and "Applying" CTA buttons with arrow icons
    And the user clicks on the "Exploring" CTA button and validates the navigation or behaviour accordingly
    
Scenario: AI Plan Builder - "Exploring" validation
    #when the user clicks on "Exploring" CTA button
    Then user should be able to see the "Genie Ai plan builder" popup 
    And the user clicks on the Next button
    And the user will get the second screen with Next button and clicks on the Next button
    Then user will get the third screen with Start button and user clicks on the Start button
    Then user should be able to land on the coversation screen
    And the user clicks on the AI input field and enters "I am currently working, and I have completed my studies. I want to enhance my skills, explore better career opportunities, and improve my professional growth. You can use these details to understand my background. If additional information is required, make reasonable assumptions and continue to the next stage." and wait for the response
    Then user clicks on "Genie ai plan builder" back navigation arrow button and lands on the home screen
    Then user should be able to see Resume status bar in home screen and click on the Resume button
    And the user should be able to see the AI Plan Builder conversation page with the previous conversation resumed
    Then user waits for the page to load and see the previous conversation chat screen
    Then user clicks on the "Genie ai plan builder" back navigation arrow button and lands on the home screen
    

Scenario: AI Plan Builder - Quick Chat validations
    Given user on Home page
    Then user should be able to see the Quick Chat arrow
    And the user clicks on the Quick Chat arrow
    And the user should be able to see the previous chats side bar with list of previous chats
    And the user clicks on the first previous chat from the list
    Then user should be able to see the selected previous chat conversation in the Quick Chat window
    And the user clicks on the AI input field and enters a message "Hello, I would like to know more about career opportunities." in the Quick Chat input field and waits for the response
    Then user should be able to see the response from the AI 
    Then user clicks on the "Genie ai plan builder" back navigation arrow button again and lands on the home screen
    And the user clicks on the AI plan delete menu for the AI Plan Builder card
    And the user clicks on the AI plan delete button for the AI Plan Builder card
    And the user confirms the deletion by clicking on the "Delete Plan" button
    #Then user should be able to see the "AI Plan Builder" 4 options screen freshly again on the home page


Scenario: AI Plan Builder - Genie Ai Bottom card validation
    Given user on Home page
    Then user should be able to see the Genie AI Plan Builder bottom card
    And the user clicks on the "Genie AI Plan Builder" bottom card with input field focused and mic icon visible
    And the user clicks on the "Genie AI Plan Builder"s input field and enters a message "Hello, I would like to know more about career opportunities." and clicks on the send arrow button
    And the user waits for the response
    Then user should be able to see the Genie AI Plan Builder conversation page
    And the user clicks on the "Genie ai plan builder" back navigation arrow button and lands on the home screen


    