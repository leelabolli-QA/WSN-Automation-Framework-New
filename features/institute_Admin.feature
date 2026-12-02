Feature: Institute Admin Login
  Scenario: Institute Admin login only
    Then current persona login should be successful

  Scenario: Institute Admin Homescreen validations
    #Then institute admin navigates through dashboard
    Then institute admin clicks on Home menu
    Then institute admin navigates with Help/support
    Then institute admin checks notifications and chat
    Then institute admin clicks on profile icon
    Then institute admin edits profile details for first name and clicks on the save button
    Then user clicks on the Account menu and then clicks on the calendar icon
    Then user clicks on the Home menu and navigates to home page
    Then user scroll down the screen and go to bottom section and navigates to the pagination and clicks on the next page button and waits for the page reload
    Then user goes to the pages dropdown and selects a 25 per page option from the dropdown and waits for the page reload
    Then user goes to the pages dropdown and selects a 50 per page option from the dropdown and waits for the page reload

Scenario: Institute admin Institute list dropdown validations
    Then user clicks on the institute list dropdown and validates the available options are displayed correctly
    Then user clicks on this institute "Test National Skill Training Instititute dev" from the dropdown and wait for the page reload

Scenario: Institute Admin Batch mode flow validations
    Then user validates the institute name is displayed correctly
    Then user clicks on the "Download Student Level Report" button and validates the downloaded file if possible
    Then user should be able to see batch mode toggle in on mode and switch to the self serve mode
    Then user clicks on the batch mode toggle button and validates the batch mode status is updated correctly
    Then user clicks on the course/program dropdown and clicks on the first course from dropdown and waits for th epage reload
    Then user clicks on the faculty dropdown and clicks on the first faculty from dropdown and waits for the page reload
    Then user clicks on the Risk category dropdown and clicks on the first risk category from dropdown and waits for the page reload
    Then user navigates to the Batch status section and clicks on active button and then clicks on the inactive button 
    Then user clicks on the clear button and reset the all filter selections
    Then user validates that all filter selections are cleared successfully 

Scenario: Institute Admin - Batch details tooltip messages validations
    Then user goes to the Batch details section and hovers on the Batch details i icon 
    Then user validates the batch details tooltip is displayed correctly
    Then user goes to the Batch performance section and hovers on the Batch performance i icon
    Then user validates the batch performance tooltip is displayed correctly
    Then user goes to the Certification status section and hovers on the Certification status i icon
    Then user validates the certification status tooltip is displayed correctly
    Then user goes to the first batch in the list and hovers on the first batch and validates the batch tooltip is displayed correctly
    Then user goes to the first batch completion% value and hovers on the completion% value and validates the completion% tooltip is displayed correctly
    Then user goes to the first batch certified% value and hovers on the certified% value and validates the certified% tooltip is displayed correctly
    Then user goes to the first batch criterion 1 value and hovers on the criterion 1 value and validates the criterion 1 tooltip is displayed correctly
    Then user goes to the first batch criterion 2 value and hovers on the criterion 2 value and validates the criterion 2 tooltip is displayed correctly
    Then user goes to the first batch criterion 3 value and hovers on the criterion 3 value and validates the criterion 3 tooltip is displayed correctly
    Then user goes to the first batch criterion 4 value and hovers on the criterion 4 value and validates the criterion 4 tooltip is displayed correctly
    Then user goes to the first batch criterion 5 value and hovers on the criterion 5 value and validates the criterion 5 tooltip is displayed correctly

Scenario: Institute Admin - Batch data validations
    Then user goes to the first batch in the list and clicks on the first batch and should be able to see
    Then user clicks on the "Download Student Level Report" button and validates the downloaded file if possible
    Then user validates the risk category label and validates the certification status section
    Then user validates the student activity label and clicks on plus icon prevideo and plus icon postvideo
    Then user validates the student activity collaborate label and clicks on the first collaborate plus icon
    Then user validates the student activity assesment label and clicks on the quiz plus icon

Scenario: Institute Admin - Self serve mode flow validations
    Then user scrollup the screen and clicks on the self serve toggle button and switch to self serve mode screen
    Then waits for the self serve mode screen to be fully loaded 
    Then the user should be able to view the Self-Serve dashboard with the Executive Report tab selected by default
    #Then user clicks on the "Download Student Level Report" button and validates the downloaded file if possible
    Then user validates the "Student Enrolment Summary" card and validates the "Total Students Enrolled" count and validates the "Users Enrolled in Courses" count
    Then user validates the "Course Enrolment Summary" card and validates the "Course Enrolments" count and validates the "Course Completion" count and validates the "Microcertificates Generated" count
    Then user validates the "Courses Overview" card and then validates the "Student Enrolment Summary" card and then validates "Score Distribution by Final Score" card
    
Scenario: Institute Admin - Self serve - specific course data validations
    Then user scroll up the screen and goes to the course dropdown and selects a "DEV :: TRY LTI COURSE-Open" or "Impactful Writing Skills"course from the dropdown
    #Then user clicks on the "Download Student Level Report" button and validates the downloaded file if possible
    Then user validates the "Courses Overview" card and then validates the "Student Enrolment Summary" card and then validates "Score Distribution by Final Score" card
    Then user scroll up the screen and goes to the course dropdown and clicks on the clear button

Scenario: Institute Admin - Self serve mode - individual institute Report validations
    Then user clicks on the institute report button and validates the institute report screen is displayed correctly
    Then user should be able to see the by default "Last 6months" pre selected filter in the "month filters"dropdown 
    Then user clicks on the "Download Student Level Report" button and validates the downloaded file if possible
    Then user clicks on the "month filters" dropdown and cliks on the "last month" option from the dropdown list
    Then user clicks on the "Download Student Level Report" button and validates the downloaded file if possible
    Then user clicks on the "month filters" dropdown and cliks on the "Custom Date Range" dropdown option from the dropdown list
    Then user should be able to see the "start date from" and "start date till" fields
    Then user clicks on the "start date from" date picker and then clicks on the previous year arrow 2 times and slect the "first month" from the months list
    Then user clicks on the "start date till" date picker and then clicks on the "third month" from the months list
    Then clicks on the Apply button on the custom date range picker and validates the applied date range is reflected correctly
    Then user waits for the page to load and clicks on the "Download Student Level Report" button and validates the downloaded file if possible
    Then user goes to the course dropdown and selects a "DEV :: TRY LTI COURSE-Open" or "Impactful Writing Skills"course from the dropdown
    Then user clicks on the "Download Student Level Report" button and validates the downloaded file if possible
    Then user validates the "Courses Overview" card and then validates the "Student Enrolment Summary" card and then validates "Score Distribution by Final Score" card
    Then user scroll up the screen and goes to the course dropdown and clicks on the clear button


Scenario: Institute Admin - Jobs connect screen validations
    when the user clicks on the jobs connect menu and lands on the Dashboard screen
    Then user validates the "Profile Completion" card and validates the "Students Applied" card
    Then user see the last 6months by default selected option in the dropdown and then clicks on the dropdwon and selects the last year option from the dropdown
    Then user clicks on the download report dropdown and then clicks on the "Student Job Application Report" option and then clicks on the "Student Profile Completion Report" option
    Then institute admin validates the "Application Distribution" section
    #Then user clicks on the jobs menu from left side menubar and lands on the jobs screen
    #Then user goes to the page dropdown and clicks on the dropdown and then selects the 25 pages first and wait to load the page
    #Then user again clicks on the dropdown and selects the 50 pages option and wait for the page to load
    #Then user clicks on the pagination next arrow 2 times and wait for the page to load
    #Then user goes to the search bar and clicks on the input field and search with "QA Engineer" and wait for the page to load
    #Then user sees the search results for "QA Engineer"
    #Then user clicks on the "QA Engineer" job card from the search results
    #Then user see the "Job Details" tab and scrolls down the screen and validates the job details
    #Then user clicks on the "Learners Applied" tab and validates the applied learners list
    #Then user again clicks on the jobs menu from left side menubar and lands on the jobs screen
    #Then user clicks on the All dropdown and click on the "With Applicants" option and wait for the page to load
    #Then user see the jobs listed with applicants and click on the first job card
    #Then user lands on the jobs details screen and validates the job details
    #Then user clicks on the "Learners Applied" tab and validates the applied learners list
    
Scenario: Institute Admin - Logout validations
    Then user clicks on the Account menu and clicks on the "Logout" button

