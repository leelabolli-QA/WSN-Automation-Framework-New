Feature: Student CA Management

  @ca-01 @ca-card
  Scenario: Create a new student account
    Given the user opens the WSN application
    When the user clicks on "Continue with Email"
    And the user enters a valid email address manually
    And the user enters the OTP manually
    And the user completes the registration form
    And the user clicks on "Submit"
    Then the user should be registered successfully
    And the user should reach the application

  @ca-02 @ca-card
  Scenario: Set up Career Advisor passions
    Given user is on homepage
    Then user validates the CA card in homepage and click on it
    Then user validates the CA card details in the subsequent page
    Then user selects the "BUSINESS_AND_MARKETING_HEADER" card and then select the first option (Animal Care & Veterinary) checkboxes from the list and click on the save button
    Then user selects the "Arts & Design" card and then select the first 2 options(Drawing & Illustration, Fashion Design) checkboxe from the list and click on the save button
    Then user click on submit button in passions section

  @ca-03 @ca-card @ca-continue
  Scenario: Answer Career Advisor questionnaire and complete role setup
    Then user clicks on one pick male character image for 1 turn and female character image for next turn in the "Pick a character to begin" popup
    Then user answers all the questionnaire questions until the profile setup is completed
    Then user clicks on pick roles card if it's clickable or else wait for few seconds so it will close automatically
    Then user clicks on got it button
    Then user clicks on firstjob role and clicks on like image button and clicks on first save button
    Then user clicks on first back button
    Then user clicks on secondjob role and clicks on second save button
    Then user clicks on second back button
    Then user clicks on thirdjob role and clicks on third save button
    Then user clicks on third back button

  @ca-04 @ca-card @ca-roles-search
  Scenario: Search roles and save a job
    Given user is on Career Advisor page
    Then user clicks on search roles
    Then user enters jobrole and add the first job as add saved
    Then user clicks on save menu header and validates the saved job
    Then user clicks on compare roles
    Then user clicks on first and second checkbox in search results and clicks on compare button

  @ca-05 @ca-card @ca-roles-compare
  Scenario: Compare selected roles
    Given user is on Career Advisor page
    Then user clicks on compare roles
    Then user clicks on first and second checkbox in search results and clicks on compare button

  #@ca-06 @roles
  #Scenario: Recommended roles explain why they were recommended
    #Given user is on homepage
    #Then user validates the why this recommendation option on recommended roles

  @ca-07 @search
  Scenario: Search returns matching job roles
    Given user is on homepage
    Then user clicks on search roles
    Then user searches for the job role "Developer"
    Then user validates the search results are returned
  @ca-08 @search @negative
  Scenario: Search shows no related jobs for an unmatched query
    Given user is on homepage
    Then user clicks on search roles
    Then user searches for the job role "zzzqqqxyz123notarole"
    Then user validates no related jobs are found

  @ca-09 @search
  Scenario: Search results can be cleared and searched again
    Given user is on homepage
    Then user clicks on search roles
    Then user searches for the job role "Developer"
    Then user validates the search results are returned
    Then user clears the search input
    Then user searches for the job role "Engineer"
    Then user validates the search results are returned
  @ca-10 @saved
  Scenario: Saved roles page lists saved roles with compare option
    Given user is on homepage
    Then user clicks on save menu header and validates the saved job
    Then user validates the saved roles page

  @ca-11 @roledetail
  Scenario: Open a recommended role and validate its job description
    Given user is on homepage
    Then user opens the first recommended role
    Then user validates the role detail tabs
    Then user validates the job description of the role

  @ca-12 @roledetail
  Scenario: Job information sections expand on the role detail page
    Given user is on homepage
    Then user opens the first recommended role
    Then user expands all job information sections

  @ca-13 @roledetail
  Scenario: Career pathways are listed for a role
    Given user is on homepage
    Then user opens the first recommended role
    Then user opens the career pathways tab and validates the pathways

  @ca-14 @roledetail
  Scenario: Personal traits compare the profile against the role
    Given user is on homepage
    Then user opens the first recommended role
    Then user opens the personal traits tab and validates the traits

  @ca-15 @roledetail
  Scenario: Potential employers are listed for a role
    Given user is on homepage
    Then user opens the first recommended role
    Then user opens the employers tab and validates the potential employers

  @ca-16 @roledetail
  Scenario: Role availability and salary details are shown by city tier
    Given user is on homepage
    Then user opens the first recommended role
    Then user validates the availability and salary details of the role
    

  #@ca-17 @roledetail
  #Scenario: Skill centres are listed for a role
    #Given user is on homepage
    #Then user opens the first recommended role
    #Then user validates the skill centres section of the role

  @ca-18 @ca-card @ca-share-report
  Scenario: Validate Career Advisor share report
    Given user is on Career Advisor page
    Then user clicks on share report and click and validates the share report options
    Then user validates self review, matched roles, and favourite roles tabs in share report section
    Then user clicks on Saved menu and removes the saved job from favourites

 #@sequential @passions @fresh-user
  #Scenario: Fresh user selects Arts and Design
   # Given user is on Career Advisor page
   # Then user validates the welocme my career advisor popup and unlock popups(These popup will close in 2-3 seconds automatically)
   # Then user selects the "Environment, Nature & Animals" card and then select the first option (Animal Care & Veterinary) checkboxes from the list and click on the save button
   # Then user selects the "Arts & Design" card and then select the first 2 options(Drawing & Illustration, Fashion Design) checkboxe from the list and click on the save button
   # Then user click on submit button in passions section

  #@sequential @profile_level2 @fresh-user
  #Scenario: Profile level 2 setup
  #  Given user is on Career Advisor page
  #  Then user validates the level 2 setup popup and proceeds
  #  Then user selects the female option one time and male option one time from the available choices in ""Pick a character to begin" popup in new user creation
  #  Then user proceeds with the level 2 setup after selecting the character
  #  Then user selects the second card in the "In school or at home, what do you enjoy more?" question screen and wait for 1 or 2seconds then automatically next screen will come
  #  Then user selects the second card in the "Doing hands-on work for some time (like fixing, assembling)" question screen and wait for 1 or 2seconds then automatically next screen will come
  #  Then
  #@sequential @questionnaires @interests
  #Scenario: Complete interests questionnaire
  #  Given user is on Career Advisor page
  #  Then user clicks on questionnaires section
  #  Then user clicks on interests card in questionnaires section and clicks on reattempt button
  #  Then user clicks on questionnaries choose button and clicks on question cards and click on next button
  #  Then user attempts all the questions in interests section and clicks on next button
  #@sequential @questionnaires @aptitudes
  #Scenario: Complete aptitudes questionnaire
  #  Given user is on Career Advisor page
  #  Then user clicks start aptitudes and answer all the questions in aptitudes section and clicks on next button
  #@sequential @questionnaires @values
  #Scenario: Complete values questionnaire
  #  Given user is on Career Advisor page
  #  Then user clicks on start values and answer all the questions in values section and clicks on next button
  #@sequential @reattempt @interests
  #Scenario: Reattempt interests section
  #  Given user is on Career Advisor page
  #  Then user clicks on interests card and clicks on reattempt button
  #  Then user slides the slider to 7 or 8 or 8 or 7 and clicks on next button
  #  Then user clicks on submit button in interests section
  #  Then user clicks on backarrow button
  #@sequential @reattempt @aptitudes
  #Scenario: Reattempt aptitudes section
  #  Given user is on Career Advisor page
  #  Then user clicks on aptitudes card and clicks on reattempt button
  #  Then user slides the slider to 7 or 8 or 8 or 7 and clicks on next button
  #  Then user clicks on submit button in aptitudes section
  #  Then user clicks on backarrow button
  #@sequential @reattempt @values
  #Scenario: Reattempt values section
  #  Given user is on Career Advisor page
  #  Then user clicks on values card and clicks on reattempt button
  #  Then user slides the slider to 7 or 8 or 8 or 7 and clicks on next button
  #  Then user clicks on submit button in values section
  #  Then user clicks on backarrow button
  #@sequential @roles @search
  #Scenario: Search roles and save a job
  #  Given user is on Career Advisor page
  #  Then user clicks on search roles
  #  Then user enters jobrole and add the first job as add saved
  #  Then user clicks on save menu header and validates the saved job
  #  Then user clicks on compare roles
  #  Then user clicks on first and second checkbox in search results and clicks on compare button
  #@sequential @roles @compare
  #Scenario: Compare roles
  #  Given user is on Career Advisor page
  #  Then user clicks on compare roles
  #  Then user clicks on first and second checkbox in search results and clicks on compare button
  #@sequential @share-report
  #Scenario: Share report validation
  #  Given user is on Career Advisor page
  #  Then user clicks on share report and click and validates the share report options
  #  Then user validates self review, matched roles, and favourite roles tabs in share report section
  #  Then user clicks on Saved menu and removes the saved job from favourites
  #@help
  #Scenario: Help icon validation
  #  Given user is on Career Advisor page
  #  Then user clicks on help icon
  # ------------------------------------------------------------------
  # Added coverage: recommendation explanations, search edge cases,
  # the saved-roles page and About.
  #
  # These are deliberately NOT tagged @sequential - each one re-enters CA from
  # the dashboard, and none of them builds
  # state for the next, so they are safe to run individually or in any order.
  # ------------------------------------------------------------------
  #@roles
  #Scenario: Recommended roles explain why they were recommended
  #  Given user is on Career Advisor page
  #  Then user validates the why this recommendation option on recommended roles
  #@search
  #Scenario: Search returns matching job roles
  #    Given user is on Career Advisor page
  #    Then user clicks on search roles
  #    Then user searches for the job role "Developer"
  #    Then user validates the search results are returned
  #@search @negative
  #Scenario: Search shows no related jobs for an unmatched query
  #    Given user is on Career Advisor page
  #    Then user clicks on search roles
  #    Then user searches for the job role "zzzqqqxyz123notarole"
  #    Then user validates no related jobs are found
  #@search
  #Scenario: Search results can be cleared and searched again
  #    Given user is on Career Advisor page
  #    Then user clicks on search roles
  #    Then user searches for the job role "Developer"
  #    Then user validates the search results are returned
  #    Then user clears the search input
  #    Then user searches for the job role "Engineer"
  #    Then user validates the search results are returned
  #@saved
  #Scenario: Saved roles page lists saved roles with compare option
  #    Given user is on Career Advisor page
  #    Then user clicks on save menu header and validates the saved job
  #    Then user validates the saved roles page
  #@about
  #Scenario: About page describes the app and its key features
  #    Given user is on Career Advisor page
  #    Then user clicks on about icon
  #    Then user validates the about page details
