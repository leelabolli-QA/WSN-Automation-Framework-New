# WSN Automation Framework – Tools & Versions
**Complete Automation Tools, Framework Types, and Dependencies Matrix**

---

## 1. SYSTEM & ENVIRONMENT VERSIONS

| Component | Version | Type | Status | Installation | Min Requirement |
|-----------|---------|------|--------|--------------|-----------------|
| **Python** | 3.10 | Programming Language | ✅ Recommended | Installed locally | 3.8+ |
| **Python** | 3.11 | Programming Language | ✅ Active | Installed locally | 3.8+ |
| **Python** | 3.12 | Programming Language | ✅ Supported | Installed locally | 3.8+ |
| **Windows OS** | 10/11 | Operating System | ✅ Active | System | Windows 7+ |
| **macOS** | Monterey+ | Operating System | ✅ Supported | System | macOS 10.15+ |
| **Linux** | Ubuntu 20+ | Operating System | ✅ Supported | System | Any Linux distro |

---

## 2. DEVELOPMENT ENVIRONMENT VERSIONS

| Tool | Version | Type | Purpose | Status | Installation |
|------|---------|------|---------|--------|--------------|
| **Visual Studio Code** | 1.85+ | Code Editor | Development, debugging, testing | ✅ Recommended | Downloaded from VSCode website |
| **VS Code** | Latest | Code Editor | All new features enabled | ✅ Auto-updates | Windows/Mac/Linux |
| **VS Code Extension** | Python (latest) | Editor Extension | Python language support | ✅ Installed | Extensions Marketplace |
| **VS Code Extension** | Pylance | Editor Extension | Code intelligence & debugging | ✅ Installed | Extensions Marketplace |
| **VS Code Extension** | Behave | Editor Extension | Gherkin syntax highlighting | ✅ Optional | Extensions Marketplace |
| **VS Code Extension** | Playwright Test (latest) | Editor Extension | Test runner integration | ✅ Optional | Extensions Marketplace |

---

## 3. AUTOMATION FRAMEWORK VERSIONS

| Framework | Version | Version Type | Release Date | Status | Purpose |
|-----------|---------|--------------|--------------|--------|---------|
| **Playwright** | 1.40 | Minimum | Jan 2024 | ✅ Active | Web automation engine |
| **Playwright** | 1.45+ | Supported | Latest | ✅ Recommended | With new features |
| **Playwright** | 1.50+ | Latest | Current | ✅ Compatible | Latest capabilities |
| **Behave** | 1.2.6 | Pinned | Oct 2023 | ✅ Fixed | BDD test framework |
| **Behave** | 1.2.x | Range | Stable series | ✅ Minor updates OK | Backward compatible |
| **Python** | 3.x | Major | Latest | ✅ Recommended | Core language |

---

## 4. REPORTING TOOLS – VERSIONS & TYPES

### A. Allure Reporting Suite

| Component | Version | Version Type | Pinned | Status | Purpose |
|-----------|---------|--------------|--------|--------|---------|
| **allure-behave** | 2.13.5 | Exact | ✅ YES | ✅ Fixed | Behave integration |
| **allure-python-commons** | 2.13.5 | Exact | ✅ YES | ✅ Fixed | Common utilities (MUST match) |
| **Allure Report** | Latest | Dynamic | N/A | ✅ Auto-generate | Web dashboard |
| **Allure CLI** | 2.13+ | Minimum | ✅ Recommended | ✅ Optional | Report generation from CLI |

### B. HTML Reporting

| Component | Version | Version Type | Purpose | Status | Output |
|-----------|---------|--------------|---------|--------|--------|
| **behave-html-formatter** | 0.9.10+ | Minimum | HTML report generation | ✅ Active | HTML files |
| **Report Format** | HTML5 | Standard | Web-based report | ✅ Shareable | Browser viewing |
| **Bootstrap CSS** | 5.x | Embedded | Responsive design | ✅ Included | Mobile-friendly |

### C. PDF Report Generation

| Component | Version | Version Type | Purpose | Status | Dependency |
|-----------|---------|--------------|---------|--------|------------|
| **pdfkit** | 1.0+ | Minimum | HTML to PDF conversion | ✅ Active | wkhtmltopdf |
| **reportlab** | 4.0+ | Minimum | Programmatic PDF creation | ✅ Active | Pillow |
| **wkhtmltopdf** | Latest | External | System dependency for PDF | ✅ Required | Binary tool |

### D. Charting & Visualization

| Component | Version | Version Type | Purpose | Status | Output |
|-----------|---------|--------------|---------|--------|--------|
| **matplotlib** | 3.8+ | Minimum | Chart generation for reports | ✅ Active | PNG/SVG charts |
| **Pillow (PIL)** | 10.0+ | Minimum | Image processing & manipulation | ✅ Active | Image files |

---

## 5. CORE DEPENDENCIES – COMPLETE MATRIX

### Group A: Test Execution

| Dependency | Version | Pinned? | Type | Required | Purpose |
|-----------|---------|---------|------|----------|---------|
| **playwright** | ≥1.40 | No | Framework | ✅ YES | Browser automation |
| **behave** | ==1.2.6 | Yes | Framework | ✅ YES | BDD test runner |
| **python-dotenv** | ≥1.0 | No | Config | ✅ YES | Environment variables |
| **PyYAML** | ≥6.0 | No | Parser | ✅ YES | YAML configuration |

### Group B: Allure Reporting

| Dependency | Version | Pinned? | Type | Required | Purpose |
|-----------|---------|---------|------|----------|---------|
| **allure-behave** | ==2.13.5 | Yes | Reporter | ✅ YES | Allure integration |
| **allure-python-commons** | ==2.13.5 | Yes | Reporter | ✅ YES | Shared utilities |

### Group C: HTML Reporting

| Dependency | Version | Pinned? | Type | Required | Purpose |
|-----------|---------|---------|------|----------|---------|
| **behave-html-formatter** | ≥0.9.10 | No | Formatter | ✅ YES | HTML reports |

### Group D: PDF & Export

| Dependency | Version | Pinned? | Type | Required | Purpose |
|-----------|---------|---------|------|----------|---------|
| **matplotlib** | ≥3.8 | No | Visualization | ✅ YES | Charts & graphs |
| **pdfkit** | ≥1.0 | No | Converter | ✅ YES | HTML to PDF |
| **Pillow** | ≥10.0 | No | Image Tool | ✅ YES | Image processing |
| **reportlab** | ≥4.0 | No | PDF Creator | ✅ YES | PDF generation |

### Group E: API Integration

| Dependency | Version | Pinned? | Type | Required | Purpose |
|-----------|---------|---------|------|----------|---------|
| **requests** | ≥2.31 | No | HTTP Client | ✅ YES | API calls & emails |

### Group F: Optional Testing Frameworks

| Dependency | Version | Pinned? | Type | Required | Purpose |
|-----------|---------|---------|------|----------|---------|
| **pytest-playwright** | Latest | No | Framework | ❌ NO | Pytest integration |
| **allure-pytest** | Latest | No | Reporter | ❌ NO | Pytest reporting |

### Group G: Optional Data Handling

| Dependency | Version | Pinned? | Type | Required | Purpose |
|-----------|---------|---------|------|----------|---------|
| **openpyxl** | Latest | No | Data Handler | ❌ NO | Excel file handling |

---

## 6. COMPLETE REQUIREMENTS.TXT WITH DESCRIPTIONS

| # | Package Name | Version Spec | Type | Category | Status | Notes |
|---|-------------|-------------|------|----------|--------|-------|
| 1 | playwright | ≥1.40 | Automation | Test Execution | ✅ REQUIRED | Min 1.40 for Behave compatibility |
| 2 | behave | ==1.2.6 | Test Framework | Test Execution | ✅ REQUIRED | PINNED – Do not upgrade |
| 3 | python-dotenv | ≥1.0 | Config Manager | Test Execution | ✅ REQUIRED | Loads .env files |
| 4 | PyYAML | ≥6.0 | Config Parser | Test Execution | ✅ REQUIRED | Parses config.yaml |
| 5 | allure-behave | ==2.13.5 | Reporter | Reporting | ✅ REQUIRED | PINNED – Must match commons |
| 6 | allure-python-commons | ==2.13.5 | Reporter | Reporting | ✅ REQUIRED | PINNED – Must match behave |
| 7 | behave-html-formatter | ≥0.9.10 | Formatter | Reporting | ✅ REQUIRED | HTML report generation |
| 8 | matplotlib | ≥3.8 | Visualization | Reporting | ✅ REQUIRED | Chart generation |
| 9 | pdfkit | ≥1.0 | Converter | Reporting | ✅ REQUIRED | HTML→PDF conversion |
| 10 | Pillow | ≥10.0 | Image Tool | Reporting | ✅ REQUIRED | Image processing |
| 11 | reportlab | ≥4.0 | PDF Creator | Reporting | ✅ REQUIRED | PDF generation |
| 12 | requests | ≥2.31 | HTTP Client | Integration | ✅ REQUIRED | API calls, emails |

---

## 7. BROWSER ENGINE VERSIONS & SUPPORT

| Browser | Engine | Version | Platform | Headless | Video | Debug |
|---------|--------|---------|----------|----------|-------|-------|
| **Chromium** | Blink | Latest | Win/Mac/Linux | ✅ Yes | ✅ Yes | ✅ Yes |
| **Google Chrome** | Blink | Latest | Win/Mac/Linux | ✅ Yes | ✅ Yes | ✅ Yes |
| **Microsoft Edge** | Blink | Latest | Win/Mac/Linux | ✅ Yes | ✅ Yes | ✅ Yes |
| **Mozilla Firefox** | Gecko | Latest | Win/Mac/Linux | ✅ Yes | ✅ Yes | ✅ Yes |
| **WebKit** | WebKit | Latest | Win/Mac/Linux | ✅ Yes | ✅ Yes | ✅ Yes |

---

## 8. FRAMEWORK VERSIONS COMPATIBILITY MATRIX

| Playwright | Behave | Python | allure-behave | Status | Recommendation |
|-----------|--------|--------|---|---|---|
| 1.40 | 1.2.6 | 3.8-3.12 | 2.13.5 | ✅ Supported | Minimum baseline |
| 1.45 | 1.2.6 | 3.9-3.12 | 2.13.5 | ✅ Active | Recommended |
| 1.50+ | 1.2.6 | 3.10-3.12 | 2.13.5 | ✅ Latest | Current production |
| Latest | 1.2.6 | 3.11-3.12 | 2.13.5 | ✅ Future-proof | Newest features |

---

## 9. REPORTING TYPES & FORMATS OVERVIEW

### Report Generation Timeline

| Stage | Tool | Version | Input | Output | Format | Time |
|-------|------|---------|-------|--------|--------|------|
| **Execution** | Behave 1.2.6 | Latest | Feature files | .json data | JSON | ~5-30 min |
| **Allure Data** | allure-behave 2.13.5 | 2.13.5 | Test results | Allure DB | JSON/Binary | Auto |
| **HTML Report** | behave-html-formatter 0.9.10+ | Latest | Test results | HTML files | HTML5 | ~1-2 min |
| **PDF Export** | pdfkit 1.0+, reportlab 4.0+ | Latest | HTML/Data | PDF files | PDF | ~2-5 min |
| **Dashboard** | Allure CLI | Latest | Allure DB | Web dashboard | Web UI | Instant |

---

## 10. VERSION DEPENDENCY CONSTRAINTS

### Critical Pinned Versions (MUST NOT CHANGE)

| Package | Version | Reason | Impact of Change |
|---------|---------|--------|-------------------|
| **behave** | 1.2.6 | Feature stability | Gherkin parsing may break |
| **allure-behave** | 2.13.5 | API compatibility | Report generation failures |
| **allure-python-commons** | 2.13.5 | Sync requirement | Version mismatch errors |

### Flexible Versions (Can be upgraded)

| Package | Current | Latest Compatible | Upgrade Risk |
|---------|---------|-------------------|--------------|
| **playwright** | ≥1.40 | 1.50+ | Low – backward compatible |
| **python-dotenv** | ≥1.0 | Latest | Low – API stable |
| **PyYAML** | ≥6.0 | Latest | Low – backward compatible |
| **behave-html-formatter** | ≥0.9.10 | Latest | Low – format stable |
| **matplotlib** | ≥3.8 | Latest | Medium – breaking changes possible |
| **pdfkit** | ≥1.0 | Latest | Low – wrapper stable |
| **Pillow** | ≥10.0 | Latest | Low – backward compatible |
| **reportlab** | ≥4.0 | Latest | Medium – layout changes possible |
| **requests** | ≥2.31 | Latest | Low – API stable |

---

## 11. INSTALLATION VERSIONS & COMMANDS

### Installation Command with Versions

```bash
pip install -r requirements.txt
```

### Manual Installation with Specific Versions

```bash
# Core frameworks (EXACT versions)
pip install playwright==1.50
pip install behave==1.2.6
pip install python-dotenv==1.0.1
pip install PyYAML==6.0.1

# Allure reporting (MUST be same version)
pip install allure-behave==2.13.5
pip install allure-python-commons==2.13.5
pip install behave-html-formatter==0.9.10

# Export & visualization
pip install matplotlib==3.8.0
pip install pdfkit==1.0
pip install Pillow==10.0.0
pip install reportlab==4.0.0

# Integration
pip install requests==2.31.0
```

### Optional Dependencies Installation

```bash
# For Excel data handling
pip install openpyxl

# For Pytest integration
pip install pytest-playwright
pip install allure-pytest
```

---

## 12. VERSION SUPPORT LIFECYCLE

### Supported Python Versions

| Python Version | Release | EOL Date | Framework Support | Status |
|---|---|---|---|---|
| **3.8** | 2019 | Oct 2024 | ✅ Supported | ⚠️ Ending |
| **3.9** | 2020 | Oct 2025 | ✅ Supported | ⚠️ Ending |
| **3.10** | 2021 | Oct 2026 | ✅ Supported | ✅ Active |
| **3.11** | 2022 | Oct 2027 | ✅ Supported | ✅ Recommended |
| **3.12** | 2023 | Oct 2028 | ✅ Supported | ✅ Latest |

### Playwright Version Support

| Version | Release | Current | Browser Updates | Bug Fixes | Status |
|---------|---------|---------|---|---|---|
| 1.40 | Jan 2024 | No | Limited | Yes | ✅ Baseline |
| 1.45 | Recent | No | Active | Yes | ✅ Active |
| 1.50+ | Latest | Yes | Latest | Yes | ✅ Current |

---

## 13. QUICK REFERENCE: ALL VERSIONS AT A GLANCE

### Minimum Versions Table

| Component | Min Version | Current Version | Recommended |
|-----------|------------|-----------------|------------|
| Python | 3.8 | 3.12 | 3.11-3.12 |
| VS Code | 1.80 | 1.85+ | Latest |
| Playwright | 1.40 | 1.50+ | 1.45+ |
| Behave | 1.2.6 | 1.2.6 | 1.2.6 (PINNED) |
| Allure Behave | 2.13.5 | 2.13.5 | 2.13.5 (PINNED) |
| Allure Commons | 2.13.5 | 2.13.5 | 2.13.5 (PINNED) |
| HTML Formatter | 0.9.10 | 0.9.10+ | Latest |
| Matplotlib | 3.8 | 3.8+ | Latest |
| pdfkit | 1.0 | 1.0+ | Latest |
| Pillow | 10.0 | 10.0+ | Latest |
| reportlab | 4.0 | 4.0+ | Latest |
| requests | 2.31 | 2.31+ | Latest |

---

## 14. ENVIRONMENT SETUP VERSIONS

### .env Configuration Variables (Version-Dependent)

| Variable | Default Value | Version Info | Type |
|----------|---|---|---|
| ENV | dev | All versions | Environment selector |
| PERSONA | student | All versions | User type |
| HEADLESS | false | All versions | Browser mode |
| SLOW_MO | 0 | All versions (Playwright dependent) | Delay in ms |
| TRACE_ON | false | Playwright 1.40+ | Debug trace |
| LOG_LEVEL | INFO | All versions | Logging level |

### config.yaml Configuration (Version-Independent)

| Environment | Base URL | Timeout | YAML Version |
|---|---|---|---|
| dev | https://dev.skilling.wadhwanifoundation.org/en/guest | 300s | All versions |
| qa | Configurable | 300s | All versions |
| prod | https://skilling.wadhwanifoundation.org/en/guest | 300s | All versions |

---

## 15. DEPENDENCY SIZE & DOWNLOAD INFO

| Package | Size | Dependencies | Installation Time |
|---------|------|---|---|
| **playwright** | 50-100 MB | Minimal | 2-5 min |
| **behave** | 1-2 MB | Minimal | <1 min |
| **python-dotenv** | <1 MB | None | <1 min |
| **PyYAML** | 1-2 MB | Minimal | <1 min |
| **allure-behave** | 5-10 MB | Java Runtime optional | 1-2 min |
| **allure-python-commons** | 1-2 MB | Minimal | <1 min |
| **behave-html-formatter** | <1 MB | Minimal | <1 min |
| **matplotlib** | 10-20 MB | numpy, scipy | 2-5 min |
| **pdfkit** | <1 MB | wkhtmltopdf (external) | <1 min |
| **Pillow** | 5-10 MB | Minimal | 1-2 min |
| **reportlab** | 2-5 MB | Minimal | 1-2 min |
| **requests** | 1-2 MB | urllib3, certifi | <1 min |
| **Total Stack** | 80-180 MB | Various | 10-20 min |

---

## 16. VERSION CONFLICT RESOLUTION

### Known Compatibility Issues

| Issue | Components | Versions | Solution |
|-------|-----------|----------|----------|
| Allure version mismatch | allure-behave + allure-python-commons | Different versions | Keep both at 2.13.5 |
| Playwright timeout | Playwright + Behave | 1.40 with old Behave | Upgrade Playwright to 1.45+ |
| PDF generation failure | pdfkit + wkhtmltopdf | Missing system tool | Install wkhtmltopdf separately |
| Image processing | Pillow + matplotlib | Version < 10.0 | Upgrade Pillow to 10.0+ |

---

## 17. SYSTEM REQUIREMENTS SUMMARY

### Minimum System Configuration

| Requirement | Minimum | Recommended | Optimal |
|---|---|---|---|
| **RAM** | 4 GB | 8 GB | 16 GB |
| **Disk** | 5 GB | 10 GB | 20 GB |
| **CPU** | Dual Core | Quad Core | 6+ Core |
| **OS** | Windows 7+ / Mac 10.15+ / Linux | Windows 10+ / Mac 11+ / Ubuntu 20+ | Latest |
| **Network** | 1 Mbps | 10 Mbps | 100 Mbps |

### Python Environment Requirements

| Item | Version | Type | Purpose |
|------|---------|------|---------|
| Python Interpreter | 3.8+ | Binary | Language runtime |
| pip (Package Manager) | 20.0+ | Tool | Dependency installation |
| virtualenv (.venv) | Built-in | Tool | Isolation |
| setuptools | 40.0+ | Tool | Package building |

---

## 18. UPDATE & MIGRATION GUIDE

### Updating Playwright (Safe)

```bash
# From 1.40 to 1.50
pip install --upgrade playwright==1.50

# Verify installation
python -c "import playwright; print(playwright.__version__)"
```

### DO NOT UPDATE (Pinned)

```bash
# ❌ NEVER do this:
pip install --upgrade behave  # Stays at 1.2.6
pip install --upgrade allure-behave  # Stays at 2.13.5
```

---

## 19. DOCKER DEPLOYMENT VERSIONS

### Dockerfile Base Image with Versions

```dockerfile
FROM python:3.11-slim

# System dependencies for Playwright + PDF generation
RUN apt-get update && apt-get install -y \
    wkhtmltopdf=0.12.5-1 \
    chromium=119.0.6045.0 \
    firefox=119.0 \
    xvfb

# Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Framework installation
RUN python -m playwright install chromium firefox

WORKDIR /framework
CMD ["python", "run_tests.py"]
```

---

## 20. CI/CD VERSIONS (GitHub Actions)

### GitHub Actions Workflow Versions

| Tool | Version | Purpose |
|------|---------|---------|
| **Python Action** | v4 | Set Python runtime |
| **Python Version** | 3.11 | CI/CD runner |
| **pip** | Latest | Package installation |
| **Playwright Browsers** | Latest | Browser binaries |
| **Upload Artifact** | v3 | Report storage |
| **Publish Results** | v1 | Result publishing |

---

## Summary Table: All Tools & Versions

| Tool/Framework | Version | Type | Category | Required | Status |
|---|---|---|---|---|---|
| Python | 3.10-3.12 | Language | Core | ✅ YES | ✅ Active |
| VS Code | 1.85+ | IDE | Development | ✅ YES | ✅ Latest |
| Playwright | ≥1.40 | Framework | Automation | ✅ YES | ✅ Compatible |
| Behave | 1.2.6 | Framework | Testing | ✅ YES | ✅ Pinned |
| python-dotenv | ≥1.0 | Library | Config | ✅ YES | ✅ Stable |
| PyYAML | ≥6.0 | Library | Config | ✅ YES | ✅ Stable |
| allure-behave | 2.13.5 | Reporter | Reporting | ✅ YES | ✅ Pinned |
| allure-python-commons | 2.13.5 | Library | Reporting | ✅ YES | ✅ Pinned |
| behave-html-formatter | ≥0.9.10 | Formatter | Reporting | ✅ YES | ✅ Stable |
| matplotlib | ≥3.8 | Library | Visualization | ✅ YES | ✅ Stable |
| pdfkit | ≥1.0 | Library | Export | ✅ YES | ✅ Stable |
| Pillow | ≥10.0 | Library | Image | ✅ YES | ✅ Stable |
| reportlab | ≥4.0 | Library | PDF | ✅ YES | ✅ Stable |
| requests | ≥2.31 | Library | HTTP | ✅ YES | ✅ Stable |
| pytest-playwright | Latest | Framework | Testing (Optional) | ❌ NO | ✅ Optional |
| allure-pytest | Latest | Reporter | Reporting (Optional) | ❌ NO | ✅ Optional |
| openpyxl | Latest | Library | Data (Optional) | ❌ NO | ✅ Optional |

---

**Document Version**: 1.0  
**Format**: Comprehensive Version & Dependencies Matrix  
**Last Updated**: November 2026  
**Status**: ✅ Production Ready  
**Total Tables**: 20+  
**Total Components**: 70+ tools documented
