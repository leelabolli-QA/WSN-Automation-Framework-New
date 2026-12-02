# Web Automation – Tools & Technologies
**WSN Automation Framework - Comprehensive Details**

---

## 📋 Core Technologies

### 1. **Python** – Programming Language
- **Role**: Core programming language for the entire automation framework
- **Version**: Python 3.x (managed via `requirements.txt`)
- **Usage**: All test scripts, page objects, utilities, and configuration management
- **Key Features**:
  - Object-oriented programming for Page Object Model (POM) implementation
  - Cross-platform compatibility (Windows, macOS, Linux)
  - Rich ecosystem of testing and reporting libraries
- **Location in Project**: All `.py` files across the framework

### 2. **Visual Studio Code** – Development Environment
- **Role**: Primary IDE for development, debugging, and test execution
- **Installation**: `.vscode/` configuration folder with workspace settings
- **Advantages**:
  - Integrated terminal for running tests
  - Python extension support (Pylance for intelligent code completion)
  - Built-in Git integration
  - Debugging capabilities with breakpoints
  - Extensions for test discovery and execution

### 3. **Playwright** – Web UI Automation Framework
- **Version**: `playwright>=1.40` (from `requirements.txt`)
- **Role**: Primary web automation library for cross-browser testing
- **Capabilities**:
  - Supports Chromium, Firefox, WebKit engines
  - High-speed automation with minimal overhead
  - Built-in screenshot and video recording
  - Network interception and mocking
  - Handling dialogs, popups, and navigation
- **Implementation**: Used in `pages/base_page.py` for all browser interactions

### 4. **Playwright Python** – Browser Automation Bindings
- **Role**: Python bindings for Playwright browser automation
- **Sync API**: Uses `playwright.sync_api` for synchronous test execution
- **Key Methods**:
  - `sync_playwright()` - Initialize browser context
  - `page.locator()` - Element location and interaction
  - `page.goto()` - Navigate to URLs
  - `page.screenshot()` - Capture page screenshots
  - `page.wait_for()` - Wait for element states

### 5. **Behave** – Test Execution Framework
- **Version**: `behave==1.2.6` (from `requirements.txt`)
- **Role**: BDD (Behavior-Driven Development) test framework
- **Key Features**:
  - Gherkin syntax support for readable test scenarios
  - Feature files written in natural language (`.feature` files)
  - Step definitions in Python for test logic
  - Automatic test discovery and execution
  - Built-in reporting capabilities
- **Location in Project**:
  - Feature files: `features/` directory
  - Step definitions: `features/steps/` directory (for Behave hooks)
  - Configuration: `behave.ini` file

### 6. **Page Object Model (POM)** – Framework Design Pattern
- **Purpose**: Encapsulates page elements and interactions into reusable objects
- **Benefits**:
  - Improves code maintainability
  - Reduces code duplication
  - Centralizes element locators
  - Simplifies test updates when UI changes
- **Implementation in Project**:
  - **Base Class**: `pages/base_page.py` - Common interactions for all pages
  - **Page Objects**: Individual pages in `pages/` directory
    - `login_page.py` - Login functionality
    - `mentor_page.py` - Mentor-specific features
    - `mentor_profile_page.py` - Mentor profile management
    - `settings_page.py` - Settings and preferences
  - **Locators**: Element locators stored in separate files
  - **Actions**: Business logic separated from Gherkin step definitions

---

## 📊 Reporting Tools

### 7. **Allure Reports** – Detailed Test Execution Reporting
- **Versions**:
  - `allure-behave==2.13.5` - Behave integration
  - `allure-python-commons==2.13.5` - Common utilities (must match version)
- **Role**: Professional test execution reporting with rich visualizations
- **Features**:
  - Test history and trends
  - Failure analysis with screenshots and logs
  - Test categorization and filtering
  - Browser and OS compatibility matrix
  - Timeline view of test execution
  - Flaky test detection
- **Generated Reports**: Located in `reports/` directory
- **Customization**: 
  - `run_tests.py` applies Wadhwani brand theme (red #C8102E, orange #F47920)
  - Custom CSS overrides for consistent branding

### 8. **HTML Reports** – Custom Execution Summary and Failure Reporting
- **Version**: `behave-html-formatter>=0.9.10` (from `requirements.txt`)
- **Role**: Summary and failure reporting in HTML format
- **Features**:
  - Test execution summary (passed, failed, skipped)
  - Detailed step-by-step results
  - Failure messages and screenshots
  - Execution duration tracking
  - Cross-browser compatibility display
- **Report Generation**: Executed via `run-report.ps1` PowerShell script
- **Formatter Option**: `-f behave_html_formatter:HTMLFormatter` in Behave CLI

---

## 🛠️ Supporting Tools & Libraries

### 9. **pip** – Python Package Management
- **Role**: Package installer for Python dependencies
- **Dependencies File**: `requirements.txt`
- **Installation Command**: `pip install -r requirements.txt`
- **Usage**: All dependencies listed in `requirements.txt` are installed via pip

### 10. **Git** – Version Control
- **Role**: Source code version control
- **Repository Configuration**: `.gitignore` excludes sensitive files
- **Ignored Files/Folders**:
  - `.env` - Environment-specific credentials
  - `.venv/` - Virtual environment
  - `reports/` - Generated test reports
  - `__pycache__/` - Python cache files
- **Workflow**: Commit code changes, track history, manage branches

### 11. **GitHub** – Source Code Repository Management
- **Repository**: `leelabolli-QA/WSN-Automation-Framework-New`
- **Remote URL**: GitHub cloud repository
- **Features**:
  - Centralized code storage
  - Collaboration and code review
  - GitHub Actions CI/CD integration capability
  - Issue and PR tracking
- **Location**: `.github/` directory for workflows and templates

### 12. **pytest-playwright** – Playwright and Pytest Integration
- **Status**: Available if pytest is configured
- **Role**: Alternative test framework integration with Playwright
- **Note**: Currently using Behave for test execution, but pytest-playwright can be used for additional test runs

### 13. **allure-pytest** – Allure Reporting Integration
- **Status**: Available if pytest is configured
- **Role**: Allure reporting for pytest-based tests
- **Compatibility**: Works alongside allure-behave

### 14. **openpyxl** – Excel Test Data Handling
- **Status**: Available if Excel data handling is configured
- **Role**: Read/write Excel files for test data management
- **Use Cases**:
  - Test data parameterization from Excel sheets
  - Dynamic test case generation
  - Data-driven testing

### 15. **python-dotenv** – Environment Configuration
- **Version**: `python-dotenv>=1.0` (from `requirements.txt`)
- **Role**: Load environment variables from `.env` file
- **Configuration File**: `.env.example` (template provided)
- **Key Variables Managed**:
  - **Run Configuration**:
    - `ENV` - Environment selection (dev, qa, prod)
    - `PERSONA` - User persona (student, faculty, mentor, etc.)
    - `HEADLESS` - Browser headless mode (true/false)
    - `SLOW_MO` - Slow motion speed (ms)
    - `TRACE_ON` - Recording trace for debugging
    - `LOG_LEVEL` - Logging level (INFO, DEBUG, ERROR)
  - **Persona Credentials**:
    - `STUDENT_USERNAME` / `STUDENT_PASSWORD`
    - `FACULTY_USERNAME` / `FACULTY_PASSWORD`
    - `MENTOR_USERNAME` / `MENTOR_PASSWORD`
    - `RM_USERNAME` / `RM_PASSWORD`
    - `CAREER_BUDDY_USERNAME` / `CAREER_BUDDY_PASSWORD`
    - `INSTITUTE_ADMIN_USERNAME` / `INSTITUTE_ADMIN_PASSWORD`
    - `ZOOM_USERNAME` / `ZOOM_PASSWORD`
  - **Environment Override**: Supports prefixed variables (DEV_, PROD_, QA_)

### Additional Supporting Libraries

#### **PyYAML** – Configuration File Parsing
- **Version**: `PyYAML>=6.0`
- **Role**: Parse YAML configuration files
- **Usage**: `config/config.yaml` for multi-environment configuration
- **Supported Environments**: dev, qa, prod with base URLs and timeouts

#### **matplotlib** – Charting for Reports
- **Version**: `matplotlib>=3.8`
- **Role**: Generate charts and visualizations for executive reports
- **Use Cases**: Test metrics, execution trends, success rate charts

#### **pdfkit** – PDF Generation
- **Version**: `pdfkit>=1.0`
- **Role**: Convert HTML reports to PDF format
- **Dependency**: Requires wkhtmltopdf system tool

#### **Pillow** – Image Processing
- **Version**: `Pillow>=10.0`
- **Role**: Image manipulation and processing
- **Use Cases**: Screenshot processing, image comparisons, report image insertion

#### **reportlab** – PDF Document Generation
- **Version**: `reportlab>=4.0`
- **Role**: Generate programmatic PDF reports
- **Usage**: Executive reports with tables, images, and custom styling

#### **requests** – HTTP Client
- **Version**: `requests>=2.31`
- **Role**: HTTP requests for API interactions
- **Use Cases**: Email notifications, Microsoft Graph API calls

---

## 🌐 Browser Support

### Supported Browsers
The framework supports automation across multiple browser engines through Playwright:

| Browser | Engine | Rendering | Notes |
|---------|--------|-----------|-------|
| **Google Chrome** | Chromium | Blink | Default browser, most coverage |
| **Chromium** | Chromium | Blink | Headless testing, lightweight |
| **Microsoft Edge** | Chromium | Blink | Enterprise browser compatibility |
| **Mozilla Firefox** | Gecko | Quantum | Cross-engine validation |
| **WebKit** | WebKit | Safari Engine | MacOS/iOS compatibility testing |

### Cross-Browser Testing Strategy
- **Default**: Chromium for fast feedback
- **Validation**: Run full suite on Chrome, Firefox, and Edge
- **Mobile**: WebKit for responsive design testing
- **Headless Mode**: Controlled via `HEADLESS` environment variable
- **Slow Motion**: Configurable via `SLOW_MO` for visual debugging

---

## 🎯 Automation Capabilities

### 1. **Page Object Model Architecture**
- Structured design with reusable page components
- Separation of concerns: locators vs. actions vs. business logic
- Inheritance from `BasePage` for common operations
- Easy to extend for new pages and features

### 2. **Reusable Automation Scripts**
- **Base Methods** (`pages/base_page.py`):
  - `click()` - Click elements with logging and highlighting
  - `enter_text()` - Type text with validation
  - `get_text()` - Extract and return text
  - `wait_for_visible()` - Wait for element visibility
  - `select_dropdown()` - Handle dropdown selections
  - `scroll()` - Scroll to elements
  - `navigate()` - Navigate to URLs
  - `take_screenshot()` - Capture page state
- **Persona-Based Pages**: Separate page objects for each user role
- **Common Pages**: Shared pages used across personas

### 3. **Cross-Browser Testing**
- Single test suite runs against multiple browsers
- Browser switching via configuration
- Consistent behavior validation across engines
- Platform-specific handling for WebKit/Safari

### 4. **UI Validations and Assertions**
- Element visibility checks
- Text content validation
- Attribute verification
- State validation (enabled, disabled, selected)
- Screenshot comparisons
- List/table data validation

### 5. **Dynamic Test Data Handling**
- Environment-based credentials (DEV_, PROD_, QA_)
- Per-persona username/password configuration
- Runtime data generation
- External data source support (Excel via openpyxl)
- Mock data injection

### 6. **Automated Execution**
- **Local Execution**: `python run_tests.py`
- **Report Generation**: `run-report.ps1` (PowerShell script)
- **CI/CD Ready**: GitHub Actions support via `.github/` workflows
- **Scheduled Runs**: Can be configured in CI/CD pipelines

### 7. **Allure and HTML Report Generation**
- **Allure Reports**:
  - Automatic capture on test failure
  - Screenshot attachment
  - Video recording capability
  - Trend analysis and history
  - Custom Wadhwani branding applied
- **HTML Reports**:
  - Behave HTML formatter integration
  - Executive summary
  - Detailed failure logs
  - Performance metrics

---

## ⚙️ Version Details

### Current Configuration

#### **Installed Versions** (from `requirements.txt`)
```
playwright          >=1.40          Latest stable
behave              ==1.2.6         Pinned for stability
python-dotenv       >=1.0           Environment configuration
PyYAML              >=6.0           Config parsing
allure-behave       ==2.13.5        MUST match commons version
allure-python-commons ==2.13.5      MUST match behave version
behave-html-formatter >=0.9.10      HTML report formatting
matplotlib          >=3.8           Chart generation
pdfkit              >=1.0           PDF export
Pillow              >=10.0          Image processing
reportlab           >=4.0           PDF generation
requests            >=2.31          HTTP client
```

#### **Framework Configuration**
- **Config File**: `config/config.yaml`
- **Environments Supported**:
  - **dev**: Development environment
    - Base URL: `https://dev.skilling.wadhwanifoundation.org/en/guest`
    - Timeout: 300 seconds
  - **qa**: Quality Assurance environment
    - Base URL: Configurable
    - Timeout: 300 seconds
  - **prod**: Production environment
    - Base URL: `https://skilling.wadhwanifoundation.org/en/guest`
    - Timeout: 300 seconds

#### **Playwright Configuration**
- Default Timeout: 10,000 ms (10 seconds)
- Short Timeout: 5,000 ms (for quick operations)
- Long Timeout: 20,000 ms (for slow operations)
- Navigation Timeout: 60,000 ms (for page loads)

#### **Behave Configuration** (`behave.ini`)
- Feature file language detection
- Step implementation discovery
- Report format configuration
- Output directory settings

---

## 📁 Project Structure

```
WSN-Automation-Framework-New/
├── config/                          # Configuration files
│   ├── config.yaml                 # Multi-environment settings
│   └── env_config.py              # Python config loader
├── features/                        # Gherkin test scenarios
│   ├── mentor.feature             # Mentor user scenarios
│   ├── student_features/          # Student persona tests
│   ├── faculty_features/          # Faculty persona tests
│   └── steps/                     # Step definitions
├── pages/                          # Page Objects
│   ├── base_page.py              # Base class with common methods
│   ├── login_page.py             # Login screen
│   ├── mentor_page.py            # Mentor features
│   ├── mentor_profile_page.py    # Mentor profile
│   ├── settings_page.py          # Settings screen
│   ├── student_persona/          # Student-specific pages
│   ├── faculty_pages/            # Faculty-specific pages
│   └── rm_pages/                 # RM-specific pages
├── locators/                       # Element locators
├── utils/                          # Utility modules
│   ├── logger.py                 # Logging configuration
│   └── helpers.py                # Common helper functions
├── tests/                          # Additional test modules
├── reports/                        # Generated test reports
│   ├── allure-report/            # Allure report output
│   └── html-report/              # HTML report output
├── scripts/                        # Helper scripts
├── requirements.txt               # Python dependencies
├── run_tests.py                  # Main test runner
├── run-report.ps1               # Report generation script
├── behave.ini                   # Behave configuration
├── .env.example                 # Environment template
├── .gitignore                   # Git ignore rules
└── WSN_AUTOMATION_FRAMEWORK.md  # Framework documentation
```

---

## 🚀 Getting Started

### Installation Steps
1. **Clone Repository**
   ```bash
   git clone <repository-url>
   cd WSN-Automation-Framework-New
   ```

2. **Create Virtual Environment**
   ```bash
   python -m venv .venv
   .venv\Scripts\activate  # Windows
   source .venv/bin/activate  # macOS/Linux
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure Environment**
   ```bash
   cp .env.example .env
   # Edit .env with actual credentials and settings
   ```

5. **Run Tests**
   ```bash
   python run_tests.py
   ```

6. **View Reports**
   ```powershell
   .\run-report.ps1
   ```

---

## 📝 Key Features Summary

| Feature | Tool/Technology | Status |
|---------|-----------------|--------|
| Test Execution | Behave + Playwright | ✅ Active |
| BDD Scenarios | Gherkin Syntax | ✅ Active |
| Cross-Browser | Playwright | ✅ Chromium, Firefox, WebKit, Edge |
| Reporting | Allure + HTML | ✅ Active |
| Configuration | PyYAML + python-dotenv | ✅ Multi-environment |
| Data Handling | openpyxl (optional) | ✅ Ready |
| Credentials | .env file | ✅ Secured |
| Version Control | Git + GitHub | ✅ Active |

---

## 🔗 Related Documentation

- **Framework Guide**: [WSN_AUTOMATION_FRAMEWORK.md](./WSN_AUTOMATION_FRAMEWORK.md)
- **Environment Configuration**: [.env.example](./.env.example)
- **Feature Tests**: [features/mentor.feature](./features/mentor.feature)
- **Base Page Class**: [pages/base_page.py](./pages/base_page.py)

---

**Document Version**: 1.0  
**Last Updated**: November 2026  
**Framework**: WSN Automation Framework (Behave + Playwright)
