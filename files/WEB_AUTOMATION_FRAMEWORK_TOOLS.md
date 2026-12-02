# Web Automation – Tools & Technologies
**WSN Automation Framework - Complete Tooling Overview**

---

## Core Tools

1. **Playwright** – Cross-browser web UI automation framework supporting Chromium, Firefox, Edge, and WebKit. Provides high-speed automation with built-in screenshot, video recording, and network interception capabilities.

2. **Python** – Core programming language for test development, scripting, and automation logic. Supports cross-platform execution (Windows, macOS, Linux) and provides rich ecosystem of testing libraries.

3. **Behave** – Behavior-Driven Development (BDD) test framework that executes Gherkin-written test scenarios. Enables readable test specifications that can be understood by business stakeholders and technical teams.

4. **Page Object Model (POM)** – Framework design pattern that encapsulates page elements and interactions into reusable objects. Improves code maintainability, reduces duplication, and centralizes element locators in a single location.

5. **BasePage Class** – Shared Python class containing all common Playwright interactions for page automation. Provides single source of truth for wait durations, element resolution, text entry, clicking, scrolling, assertions, and other UI operations.

---

## Reporting & Execution Tools

6. **Allure Reports** – Professional test execution reporting framework that generates detailed dashboards with test history, trend analysis, failure screenshots, and flaky test detection. Supports custom branding and themes.

7. **Behave HTML Formatter** – HTML report generation tool that creates summary and detailed execution reports. Provides pass/fail statistics, step-by-step results, execution duration tracking, and failure details in HTML format.

8. **Newman** – Command-line tool for executing Postman collections (note: used for API testing in this ecosystem). Can be integrated for parallel test execution and CI/CD pipeline automation if API tests are included.

---

## Supporting Technologies & Libraries

9. **Python Package Manager (pip)** – Dependency and package management system for Python. Installs all framework dependencies from `requirements.txt` and manages version compatibility.

10. **Git** – Distributed version control system for source code management, history tracking, and branch management. Configured with `.gitignore` to exclude sensitive files like `.env` and generated reports.

11. **GitHub** – Cloud-based repository hosting platform for centralized code storage, collaboration, and CI/CD integration. Repository: `leelabolli-QA/WSN-Automation-Framework-New`.

12. **python-dotenv** – Environment configuration library that loads variables from `.env` files. Manages per-environment credentials, base URLs, execution modes (headless/headed), and logging levels without exposing secrets in code.

13. **PyYAML** – YAML file parser for multi-environment configuration management. Parses `config/config.yaml` containing dev, qa, and prod environment settings including base URLs and timeouts.

14. **pytest-playwright** – Optional integration library between Pytest test framework and Playwright. Available as alternative to Behave for organizations preferring unittest-style assertions over BDD syntax.

15. **allure-pytest** – Optional Allure reporting integration for Pytest-based tests. Used alongside allure-behave to provide unified reporting for mixed test frameworks if both Behave and Pytest tests are executed.

16. **openpyxl** – Excel file manipulation library for data-driven testing. Enables parameterization of test cases from Excel sheets and dynamic test data generation from external sources.

17. **matplotlib** – Data visualization library for generating charts and graphs in reports. Creates visual representations of test metrics, execution trends, and success rate charts for executive dashboards.

18. **pdfkit** – HTML to PDF conversion utility for report export. Converts HTML test reports to PDF format for email distribution and archival, requires wkhtmltopdf system dependency.

19. **Pillow** – Python image processing library for screenshot manipulation and image comparisons. Processes captured screenshots, performs image-based validations, and formats images for inclusion in reports.

20. **reportlab** – Programmatic PDF document generation library for creating custom PDF reports. Enables creation of styled PDFs with tables, images, and complex layouts without requiring external tools.

21. **requests** – Python HTTP client library for API interactions and external service calls. Used for sending email notifications, calling Microsoft Graph API, and any HTTP-based integrations within test workflows.

---

## Test Framework & BDD Components

22. **Gherkin Syntax** – Human-readable test specification language used in feature files. Enables non-technical stakeholders to write and understand test scenarios using Given-When-Then format.

23. **Feature Files** – Gherkin test scenario files stored in `features/` directory. Define test cases for multiple personas (Mentor, Student, Faculty, RM, Career Buddy, Institute Admin) in readable format.

24. **Step Definitions** – Python methods that map Gherkin steps to actual test code. Located in `features/steps/` directory and implement business logic for navigating pages, entering data, and validating results.

---

## Configuration & Environment Management

25. **Environment Variables (.env file)** – Configuration file containing:
   - **Execution Settings**: ENV (dev/qa/prod), PERSONA (user type), HEADLESS mode, SLOW_MO (slow motion), TRACE_ON, LOG_LEVEL
   - **Persona Credentials**: STUDENT, FACULTY, MENTOR, RM, CAREER_BUDDY, INSTITUTE_ADMIN, ZOOM credentials
   - **Dynamic Loading**: Environment-prefixed variables (DEV_, PROD_, QA_) override default values based on ENV setting

26. **YAML Configuration** – Multi-environment configuration file (`config/config.yaml`) defining:
   - Base URLs for dev, qa, and prod environments
   - Default timeout values (300 seconds)
   - Per-environment override settings
   - Application-specific URL and timeout configurations

27. **Behave Configuration (behave.ini)** – Configuration file controlling Behave test framework behavior:
   - Feature file discovery and parsing
   - Step implementation search patterns
   - Report format and output directory specifications
   - Logging and debugging options

---

## Browser & Platform Support

28. **Chromium Browser Engine** – Default browser for test automation. Fastest execution, best for CI/CD pipelines, supports headless mode for containerized execution.

29. **Firefox (Gecko Engine)** – Cross-engine validation browser. Ensures tests work across Gecko-based browsers including enterprise Firefox deployments.

30. **Microsoft Edge (Chromium)** – Enterprise browser validation. Enables testing on modern Edge browser used in corporate environments.

31. **WebKit Engine** – Safari engine for responsive design and mobile testing. Validates UI consistency across WebKit-based browsers on macOS and iOS devices.

32. **Headless Mode** – Browser execution without GUI. Controlled via HEADLESS environment variable, enables fast CI/CD execution and server-based testing without display requirements.

---

## Page Object Organization

33. **Student Persona Pages** – Page objects for student user workflows including dashboard, course navigation, assignment submission, and profile management. Located in `pages/student_persona/` directory.

34. **Faculty Pages** – Page objects for faculty-specific features including course creation, student grading, assessment management, and performance dashboards. Located in `pages/faculty_pages/` directory.

35. **Mentor Pages** – Page objects for mentor features including mentee management, schedule configuration, profile management, messaging, and settings. Located in primary `pages/` directory with dedicated mentor-specific files.

36. **RM Pages** – Page objects for Relationship Manager workflows including student communication, enrollment management, and performance tracking. Located in `pages/rm_pages/` directory.

37. **Common Pages** – Shared page objects used across all personas including login, home, common settings, and cross-functional features. Located in `pages/common_pages/` directory.

38. **Locators Directory** – Centralized storage for CSS selectors and XPath expressions. Separates element identification from interaction logic for easier maintenance when UI changes occur.

---

## Execution & CI/CD Integration

39. **Test Runner Script (run_tests.py)** – Main Python script orchestrating test execution:
   - Initializes Playwright browser contexts
   - Loads environment configuration from `.env` and YAML
   - Executes Behave scenarios
   - Generates Allure report data
   - Applies custom branding to reports
   - Supports parallel execution across browsers

40. **Report Generation Script (run-report.ps1)** – PowerShell script for post-execution reporting:
   - Generates HTML reports using Behave formatter
   - Creates Allure dashboard from execution data
   - Merges reports from multiple test runs
   - Applies Wadhwani brand color theme to outputs
   - Opens reports in default web browser

41. **GitHub Actions Integration** – CI/CD pipeline support through GitHub Actions:
   - Automated test execution on code commits
   - Scheduled test runs (daily, weekly, etc.)
   - Multi-browser parallel execution capability
   - Automatic report generation and publishing
   - Integration with GitHub pull requests and deployment workflows

---

## Logging & Debugging

42. **Logger Module (utils/logger.py)** – Centralized logging configuration:
   - Configurable log levels (INFO, DEBUG, ERROR, WARNING)
   - Timestamped log entries for debugging
   - File and console output options
   - LOG_LEVEL environment variable control
   - Integration with Allure report logs

43. **Trace Recording** – Playwright trace feature enabling complete test execution recording:
   - Controlled via TRACE_ON environment variable
   - Captures network traffic, DOM state, and console logs
   - Available for debugging flaky or failed tests
   - Viewable in Playwright Inspector

44. **Screenshot Capture** – Automatic and manual screenshot functionality:
   - Screenshots on test failure captured automatically
   - Highlights failing elements before screenshots
   - Embedded in Allure and HTML reports
   - Watermarked with timestamps for reference

45. **Video Recording** – Playwright video recording capability for failed test scenarios:
   - Controlled via browser launch configuration
   - Provides visual representation of test execution flow
   - Useful for demonstrating bugs to developers
   - Embedded in detailed failure reports

---

## Version & Dependency Management

46. **requirements.txt** – Python dependency manifest specifying exact versions:
   - **Pinned Versions**: behave==1.2.6, allure-behave==2.13.5, allure-python-commons==2.13.5
   - **Minimum Versions**: playwright>=1.40, python-dotenv>=1.0, PyYAML>=6.0
   - **Optional Dependencies**: openpyxl, pytest-playwright, allure-pytest
   - **Reporting Stack**: matplotlib>=3.8, pdfkit>=1.0, Pillow>=10.0, reportlab>=4.0
   - **Integration**: requests>=2.31

47. **Virtual Environment (.venv)** – Isolated Python environment containing all dependencies:
   - Created with `python -m venv .venv`
   - Activated per session to prevent system-wide dependency conflicts
   - Excludes framework from .gitignore to keep repository clean
   - Enables parallel test environments with different Python versions

---

## Testing Patterns & Best Practices

48. **Wait Strategies** – Timeout configuration hierarchy for element interaction:
   - DEFAULT_TIMEOUT: 10,000 ms (10 seconds) for normal operations
   - SHORT_TIMEOUT: 5,000 ms (5 seconds) for quick operations
   - LONG_TIMEOUT: 20,000 ms (20 seconds) for slow operations
   - NAVIGATION_TIMEOUT: 60,000 ms (60 seconds) for page loads
   - Overridable per page using DEFAULT_TIMEOUT class attribute

49. **Assertion Patterns** – Unified assertion implementation through BasePage:
   - Text content validation
   - Element visibility checks
   - Attribute value verification
   - State validation (enabled, disabled, selected)
   - Numeric comparisons
   - List/table data validation

50. **Dynamic Wait Implementation** – Smart wait mechanisms preventing timeout issues:
   - Wait for element visibility before interaction
   - Wait for element stability (no movement) before clicking
   - Wait for navigation completion with explicit waits
   - Retry logic for flaky operations
   - Configurable timeouts per scenario

---

## Data Management & Test Data

51. **Persona Credentials Configuration** – Seven user types with separate credentials:
   - **Student**: Demo account with Yopmail email
   - **Faculty**: Placeholder for faculty credentials
   - **Mentor**: Placeholder for mentor credentials
   - **RM**: Placeholder for relationship manager credentials
   - **Career Buddy**: Placeholder for career buddy credentials
   - **Institute Admin**: Placeholder for admin credentials
   - **Zoom Integration**: Separate Zoom sandbox credentials for meeting testing

52. **Environment-Specific Data** – Data variation across environments:
   - Dev environment: Pre-configured test data, permissive timeouts
   - QA environment: Realistic test scenarios, standard timeouts
   - Prod environment: Production-like validation, longer timeouts
   - Environment override via environment variable prefixes

53. **Test Data Parameterization** – Multiple approaches for data-driven testing:
   - Scenario outline with examples in Gherkin
   - Excel-based parameterization via openpyxl (optional)
   - JSON fixtures for complex test data
   - Runtime data generation using Python utilities

---

## Report Components & Artifacts

54. **Allure Report Features** – Advanced test execution reporting:
   - Test history and trend analysis across multiple runs
   - Failure categorization and root cause analysis
   - Flaky test detection with pass/fail patterns
   - Browser and OS compatibility matrix
   - Timeline view with execution duration breakdown
   - Custom Wadhwani branding (red #C8102E, orange #F47920)

55. **HTML Report Features** – Accessible execution summary:
   - Summary statistics (passed, failed, skipped counts)
   - Detailed step-by-step results per scenario
   - Failure messages with actual vs. expected values
   - Embedded screenshots and execution duration
   - Cross-browser test compatibility display
   - Email-friendly HTML format for distribution

56. **Executive Dashboard** – High-level metrics and KPIs:
   - Overall pass/fail rate percentages
   - Execution time trends over multiple runs
   - Test coverage by persona and feature
   - Critical failure alerts and failure rate tracking
   - Automated email distribution of key metrics

---

## Framework Capabilities Summary

57. **Multi-Browser Automation** – Single test suite execution across five browser engines:
   - Simultaneous execution in Chromium, Firefox, Edge, WebKit
   - Independent browser context per test
   - Shared test logic, browser-specific handling
   - Automatic screenshot/video per browser

58. **Cross-Environment Testing** – Seamless execution across development, QA, and production:
   - Single test suite with environment switching
   - Environment-specific base URLs and timeouts
   - Environment-prefixed credential overrides
   - Consistent test scenarios across all environments

59. **Multi-Persona Testing** – Support for seven different user types in single framework:
   - Separate page objects per persona
   - Persona-specific feature files
   - Dynamic persona switching via PERSONA env variable
   - Shared common features across personas

60. **Performance Monitoring** – Tracking execution metrics and identifying bottlenecks:
   - Test execution duration per scenario
   - Page load time monitoring
   - Database query performance tracking
   - Screenshot comparison timing
   - Memory and CPU usage via Playwright profiling

---

## Integration & Extensibility

61. **Webhook Integration** – Test result notifications to external systems:
   - Post test results to Slack channels
   - Send failure alerts via email
   - Update issue tracking systems
   - Trigger downstream CI/CD jobs

62. **Custom Assertions** – Extended validation capabilities beyond standard checks:
   - Business logic assertions
   - Multi-element validation
   - Complex state validations
   - Database verification integration

63. **Plugin Architecture** – Extensible framework for custom functionality:
   - Custom reporters
   - Custom assertions and validators
   - Custom screenshot processors
   - Custom email notification templates

---

## Team & Knowledge Management

64. **Documentation** – Comprehensive framework guidance:
   - **WSN_AUTOMATION_FRAMEWORK.md** – Complete framework documentation
   - **WEB_AUTOMATION_TOOLS_DETAILS.md** – Detailed tool specifications
   - **README files** – Per-directory documentation
   - **Code comments** – Complex logic explanation

65. **Shared Utilities** – Reusable helper functions:
   - **helpers.py** – Common utility functions
   - **logger.py** – Logging configuration and methods
   - **env_config.py** – Configuration loader implementation
   - **Custom decorators** – Retry logic, logging, performance tracking

---

## Maintenance & Updates

66. **Dependency Updates** – Regular maintenance of framework dependencies:
   - Quarterly Playwright version updates for new features
   - Security updates applied immediately
   - Compatibility testing after updates
   - Version pinning for stability (Behave, Allure)
   - Optional dependency upgrades (openpyxl, pytest-playwright)

67. **Locator Maintenance** – Element selector management:
   - Centralized locator directory for easy updates
   - Consistent naming conventions
   - XPath/CSS selector documentation
   - Regular audit for stale selectors
   - Fallback locators for UI changes

---

## Production Readiness Checklist

68. **Environment Configuration** – All environments properly configured:
   - ✅ Dev environment with test data
   - ✅ QA environment with realistic scenarios
   - ✅ Prod environment with security controls
   - ✅ Credential management via .env
   - ✅ Timeout tuning per environment

69. **Error Handling** – Comprehensive error management:
   - ✅ Screenshot capture on failures
   - ✅ Detailed error messages in logs
   - ✅ Retry logic for transient failures
   - ✅ Graceful timeout handling
   - ✅ Exception categorization in reports

70. **Code Quality** – Framework code standards:
   - ✅ PEP 8 compliance (Python style guide)
   - ✅ Type hints for function parameters
   - ✅ Docstrings for complex methods
   - ✅ DRY principle (Don't Repeat Yourself) via BasePage
   - ✅ SOLID principles in architecture

---

## Quick Reference Summary

### Framework Stack
- **Language**: Python 3.x
- **Test Framework**: Behave (BDD)
- **Automation Engine**: Playwright
- **Assertion Library**: Chai (via Behave assertions)
- **Reporting**: Allure + HTML Formatter

### Supported Browsers
- Chromium (Default)
- Firefox
- Microsoft Edge
- WebKit
- Headless mode available

### Supported Environments
- Development (dev)
- Quality Assurance (qa)
- Production (prod)

### Supported Personas
- Student
- Faculty
- Mentor
- Relationship Manager (RM)
- Career Buddy
- Institute Admin
- System Admin (Zoom integration)

### Execution Modes
- Local execution (Desktop/Laptop)
- Headless execution (CI/CD servers)
- Parallel execution (Multiple browsers)
- Debug mode (Trace recording, video capture)

### Report Formats
- Allure Dashboard (Web-based)
- HTML Report (Shareable)
- PDF Export (Email-ready)

---

**Total Components**: 70 tools, technologies, and patterns documented

**Framework Status**: ✅ Production Ready

**Documentation Version**: 1.0

**Last Updated**: November 2026
