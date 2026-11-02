Feature: HPS Management
 Scenario: Create a new student account
    Given the user opens the WSN application
    When the user clicks on "Continue with Email"
    And the user enters a valid email address manually
    And the user enters the OTP manually
    And the user completes the registration form
    And the user clicks on "Submit"
    Then the user should be registered successfully
    And the user should reach the application

Scenario: setup the Location Preference in Job connect details screen
    Given user on Home page
    When the user clicks on the accounts icon and then navigates to the "Join a batch" section 
    And then enter this batch key "MVMA-2609-243A" in input field and clicks on Enroll button 
    And then refresh the screen
    When the user clicks on the profile icon and navigates to the profile screen
    And the user clicks on the "Job connect Details" tab
    Then the user should see the Job connect details section
    And the user should be able to edit the Job connect details
    Then user should see the "Location Preference" section and click on the complete this step button
    Then user should search with "Bengaluru" and select it from the search results
    And the user should see the selected location in the "Location Preference" input section
    Then user should click on the update button
    And the user should see a selected location in the "Location Preference" section and edit update button should be visible for this section
    Then user should be able to edit the "Location Preference" section and update the location to "Pune"
    And the user should see the updated location in the "Location Preference" section

Scenario: setup the Work Type Preferences in Job connect details screen
    Given user on Job connect details screen
    When the user navigates to the "Work Type Preferences" section and clicks on the complete this step button
    Then user should see the available work type options under "Select from all work types" dropdown
    And the user should be able to select first 3 presuggested work type options and click on the save button
    Then user should click on the update button
    And the user should see the selected work type preferences and edit update button should be visible for this section
    Then user should be able to edit the "Work Type Preferences" section and add the next 2(4th and 5th work types) presuggested work type options from dropdown and click on the save button
    Then user should click on the update button
    And the user should see the updated work type preferences in the "Work Type Preferences" section

Scenario: setup the Education details in Job connect details screen
    Given user on Job connect details screen
    When the user navigates to the "Education details" section and clicks on the complete this step button
    Then user should see the available education options under "Select your current or highest education" list
    Then user should select the "Below 10th" option from the list and click on the update button
    Then user should see the selected education details in the "Education details" section
    Then user should be able to edit the "Education details" section and update the education qualification with "Graduate" 
    Then user should be able to see the Select course type field with available course options
    Then user should be able to select third course type from the available options
    Then user should select the first pre populated specialization from the available options under "Select specialisation/trade" list
    Then user should click on the update button
    Then user should be able to see the updated education details in the "Education details" section

Scenario: setup the Work Experience details in Job connect details screen
    Given user on Job connect details screen
    When the user navigates to the "Work Experience details" section and clicks on the complete this step button
    Then user should see the available work experience options under "Your work experience " list and user should select the "No, I'm a fresher" option from the list and click on the update button
    Then user should see the selected work experience details in the "Work Experience details" section
    Then user should be able to edit the "Work Experience details" section and update the work experience with "Yes, I have" option
    Then user should select the experience type as "Internship" from the pre suggested list
    Then user should select the start date with first month and first year from the dropdown
    Then user should select the end date with last month and last year from the dropdown
    Then user should add the company name as "Test1 Pvt Ltd" for the work experience and add the job title as "Intern"
    Then user should clicks on the Add experience button
    Then user should see the added work experience under the "Work Experience details" section
    Then user select the experience type as "apprenticeship" from the pre suggested list
    Then user clicks on the currently working checkbox
    Then user selects the start date with second month and second year from the dropdown
    Then user should add the company name as "Test2 Pvt Ltd" for the work experience and add the job title as "Apprentice"
    Then user should clicks on the Add experience button
    Then user should see the added work experience under the "Work Experience details" section
    Then user selects the experience type as "Full time" from the pre suggested list
    Then user clicks on the currently working checkbox
    Then user should select the start date with third month from the dropdown and third year from the dropdown
    Then user should add the company name as "Test3 Pvt Ltd" for the work experience and add the job title as "Software Engineer"
    Then user should click on the update button
    Then user should be able to see the updated work experience details in the "Work Experience details" section

Scenario: setup the Language Proficiency details in Job connect details screen
    Given user on Job connect details screen
    When the user navigates to the "Language Proficiency details" section and clicks on the complete this step button
    Then user should see the available language proficiency options under "Select language proficiency" list and user should select the "English" option from the dropdown list and add the "Read,write, speak" proficiency level
    Then user should click on the update button
    Then user should see the selected language proficiency details in the "Language Proficiency details" section
    Then user should be able to edit the "Language Proficiency details" section and click on the add langauge button 
    Then select second language from dropdown and add the language proficiency as read , write only
    Then user should click on the update button
    Then user should be able to see the updated language proficiency details in the "Language Proficiency details" section

Scenario: setup the Resume details in Job connect details screen
    Given user on Job connect details screen
    Then user scroll up the screen and navigates to the "Resume details" section and clicks on the complete this step button
    Then user clicks on the "Browse & upload" button
    Then user should select the resume file from the file picker
    Then user should see the selected resume file name displayed in the "Resume details" section
    #Then user should go up and clicks on the the "Basic information" tab
    #Then user should see the "Unsaved Changes" popup and click on the "Cancel" button
    Then user should click on the update button 
    Then user should see the uploaded resume details in the "Resume details" section

Scenario: Agree terms and conditions in Job connect details screen
    Given user on Job connect details screen
    Then user navigates to the "Terms and Conditions" section and clicks on the complete this step button
    Then user should see the terms and conditions and click on the "Agree" checkbox
    #Then user should see the "Give consent & start applying" button in enable mode
    #Then user should click on the "Give consent & start applying" button
    #Then user should see the "You have given your consent to share your profile" consent message with "Jobs connect profile setup" completion status bar
    #Then user should be able to see the "View Job Openings" button and click on it
    #Then user should see the list of available job openings and click on the first job card
    #Then user should see the "Apply" button and click on it
    #Then user should see the "Submit Application" button and click on it
    #Then user clicks on the home menu in header

