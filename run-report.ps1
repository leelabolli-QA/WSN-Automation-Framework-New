<#
.SYNOPSIS
    Runs a persona's behave feature and writes reports to persona-specific paths
    so different personas no longer overwrite each other's report.

.EXAMPLE
    .\run-report.ps1 -Persona faculty
    .\run-report.ps1 -Persona student
    .\run-report.ps1 -Persona faculty -Feature .\features\faculty_all.feature -Env dev
    .\run-report.ps1 -Persona newuser -Feature .\features\newuser.feature -Env dev -Tags "@think_lti"
    .\run-report.ps1 -Persona newuser -Feature .\features\newuser.feature -Scenario "Homepage Validation"
#>
param(
    [Parameter(Mandatory = $true)]
    [string]$Persona,

    [string]$Feature,

    [string]$Env = "dev",

    [string[]]$Tags,

    [string]$Scenario
)

$ErrorActionPreference = "Stop"
$root = $PSScriptRoot
$python = Join-Path $root ".venv\Scripts\python.exe"
if (-not (Test-Path $python)) { $python = Join-Path $root "venv\Scripts\python.exe" }
if (-not (Test-Path $python)) { throw "Python environment not found. Create .venv and install requirements.txt." }

# Default feature per persona when not explicitly provided.
$defaultFeatures = @{
    "faculty" = ".\features\faculty_all.feature"
    "student" = ".\features\student.feature"
    "newuser_student"=".\features\student_CA.feature"
    "newuser_student2"=".\features\student_HPS.feature"
    "mentor"  = ".\features\mentor.feature"
    "rm"      = ".\features\rm_all.feature"
    "institute_admin" = ".\features/institute_Admin.feature"
}

$personaKey = $Persona.ToLower()
if (-not $Feature) {
    if ($defaultFeatures.ContainsKey($personaKey)) {
        $Feature = $defaultFeatures[$personaKey]
    } else {
        throw "No default feature for persona '$Persona'. Pass one with -Feature."
    }
}

foreach ($tag in $Tags) {
    if ([string]::IsNullOrWhiteSpace($tag)) {
        throw "Tag expressions must not be empty."
    }
}
if ($PSBoundParameters.ContainsKey("Scenario") -and [string]::IsNullOrWhiteSpace($Scenario)) {
    throw "Scenario name must not be empty."
}

# Persona-specific output paths (kept separate so reports don't clobber).
$allureResults = "reports/allure-results/$personaKey"
$htmlReport = "reports/html-report/$personaKey-report.html"

# Ensure the HTML report directory exists (behave creates the allure dir itself).
New-Item -ItemType Directory -Force -Path (Split-Path (Join-Path $root $htmlReport)) | Out-Null

# Clear previous Allure results for this persona so stale results from an older
# run don't accumulate (the formatter appends, which otherwise double-counts
# scenarios and resurfaces already-fixed failures in the dashboard).
$allureResultsFull = Join-Path $root $allureResults
if (Test-Path $allureResultsFull) {
    Remove-Item -Path (Join-Path $allureResultsFull '*') -Recurse -Force -ErrorAction SilentlyContinue
}

$env:ENV = $Env
$env:PERSONA = $personaKey

Write-Host "Running persona '$personaKey' | feature '$Feature'" -ForegroundColor Cyan
Write-Host "  allure-results -> $allureResults" -ForegroundColor DarkCyan
Write-Host "  html report    -> $htmlReport" -ForegroundColor DarkCyan

$behaveArgs = @(
    "-m", "behave", $Feature,
    "-f", "allure_behave.formatter:AllureFormatter", "-o", $allureResults,
    "-f", "behave_html_formatter:HTMLFormatter", "-o", $htmlReport,
    "--no-capture"
)
foreach ($tag in $Tags) {
    $behaveArgs += @("--tags", $tag)
}
if ($Scenario) {
    $scenarioPattern = "^" + [regex]::Escape($Scenario) + '(?: -- @\d+\.\d+.*)?$'
    $behaveArgs += @("--name", $scenarioPattern)
}

& $python @behaveArgs

$code = $LASTEXITCODE

# Executive stakeholder dashboard (self-contained HTML).
$dashboard = "reports/html-report/$personaKey-executive-dashboard.html"
$env:PERSONA = $personaKey
if (Get-ChildItem -LiteralPath $allureResultsFull -Filter "*-result.json" -ErrorAction SilentlyContinue | Select-Object -First 1) {
    & $python -m utils.executive_report $allureResults $dashboard
    if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
    Write-Host "  executive dashboard -> $dashboard" -ForegroundColor DarkCyan
} else {
    Write-Error "No scenario results were produced. Check the Behave output; the existing dashboard was not replaced."
    exit 1
}

Write-Host "Done (persona='$personaKey', exit=$code). Report: $htmlReport" -ForegroundColor Green
exit $code
