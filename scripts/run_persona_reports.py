"""
Run persona-specific Behave scenarios, generate Allure HTML, and generate a
comprehensive PDF report for that persona.
"""

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
from datetime import datetime
from pathlib import Path

try:
    from dotenv import load_dotenv
    _dotenv_path = Path(__file__).resolve().parent.parent / ".env"
    if _dotenv_path.exists():
        load_dotenv(dotenv_path=_dotenv_path, override=False)
except ImportError:
    pass


FEATURE_BY_PERSONA = {
    "student": "features/student.feature",
    "faculty": "features/faculty_all.feature",
    "rm": "features/rm_all.feature",
    "mentor": "features/mentor.feature",
    "institute_admin": "features/institute_Admin.feature"
}

# Feature files run by --all-features. Student features sign in as the student account.
FEATURES_BY_PERSONA = {
    "student": [
        "features/student.feature",
        "features/student_CA.feature",
        "features/student_HPS.feature",
        "features/student_B2C&Try_selfserve.feature",
    ],
    "faculty": ["features/faculty_all.feature"],
    "rm": ["features/rm_all.feature"],
    "mentor": ["features/mentor.feature"],
    "institute_admin": ["features/institute_Admin.feature"],
}

EXCLUDE_TAGS_BY_PERSONA = {
    "rm": ["faculty_only"],
}


def find_allure_executable():
    allure_home = os.getenv("ALLURE_HOME", "").strip()
    executable = "allure.bat" if os.name == "nt" else "allure"
    possible_paths = ([Path(allure_home) / "bin" / executable] if allure_home else []) + [
        Path(sys.prefix) / "report-tools" / "allure" / "bin" / executable,
        Path.home() / "scoop" / "shims" / "allure.bat",
        Path.home() / "scoop" / "shims" / "allure.cmd",
        Path.home() / "allure-2.36.0" / "bin" / "allure.bat",
        Path("C:/ProgramData/chocolatey/bin/allure.bat"),
        Path("C:/ProgramData/chocolatey/bin/allure.cmd"),
    ]
    for path in possible_paths:
        if path.exists():
            return str(path)
    return shutil.which("allure")


def report_environment():
    env = os.environ.copy()
    bundled_java = Path(sys.prefix) / "report-tools" / "java"
    java = "java.exe" if os.name == "nt" else "java"
    if env.get("JAVA_HOME") and not (Path(env["JAVA_HOME"]) / "bin" / java).is_file():
        raise RuntimeError("JAVA_HOME does not point to a Java installation.")
    if not env.get("JAVA_HOME") and not shutil.which("java") and (bundled_java / "bin" / java).is_file():
        env["JAVA_HOME"] = str(bundled_java)
    if not shutil.which("java") and not (env.get("JAVA_HOME") and
            (Path(env["JAVA_HOME"]) / "bin" / java).is_file()):
        raise RuntimeError("Java not found. Install Java or set JAVA_HOME before running reports.")
    return env


def sanitize_version(version):
    cleaned = "".join(ch if ch.isalnum() or ch in "._-" else "_" for ch in version)
    return cleaned.strip("_") or "unknown"


def write_allure_environment_file(results_dir, persona, env_name, product_version):
    env_file = Path(results_dir) / "environment.properties"
    lines = [
        f"Persona={persona}",
        f"Environment={env_name}",
        f"ProductVersion={product_version}",
        f"GeneratedAt={datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
    ]
    env_file.write_text("\n".join(lines) + "\n", encoding="utf-8")


def push_to_reports_repo(persona, env_name, product_version, report_dir, output_pdf):
    """
    Clone (or pull) a dedicated reports repo, copy the generated PDF + HTML into a
    dated folder, then commit and push.  Skips silently if REPORTS_REPO_URL is not set.

    Folder layout inside the reports repo:
        <persona>/<env>/<YYYY-MM-DD>_v<version>/
            index.html
            allure-report-<persona>-full.pdf
            metadata.json
    """
    reports_repo_url = os.getenv("REPORTS_REPO_URL", "").strip()
    if not reports_repo_url:
        print("INFO: REPORTS_REPO_URL not set — skipping push to reports repo.")
        return None

    project_root = Path(__file__).resolve().parent.parent
    local_repo_str = os.getenv("REPORTS_REPO_LOCAL_PATH", "").strip()
    local_repo = Path(local_repo_str) if local_repo_str else project_root.parent / "WSN-Test-Reports"

    if not (local_repo / ".git").exists():
        print(f"Cloning reports repo to {local_repo} ...")
        subprocess.run(["git", "clone", reports_repo_url, str(local_repo)], check=True)
    else:
        print(f"Pulling latest from reports repo at {local_repo} ...")
        subprocess.run(["git", "-C", str(local_repo), "pull", "--rebase"], check=True)

    date_stamp = datetime.now().strftime("%Y-%m-%d")
    dest_dir = local_repo / persona / env_name / f"{date_stamp}_v{sanitize_version(product_version)}"
    dest_dir.mkdir(parents=True, exist_ok=True)

    report_index = Path(report_dir) / "index.html"
    if report_index.exists():
        shutil.copy2(report_index, dest_dir / "index.html")

    output_pdf_path = Path(output_pdf)
    if output_pdf_path.exists():
        shutil.copy2(output_pdf_path, dest_dir / output_pdf_path.name)

    metadata = {
        "persona": persona,
        "environment": env_name,
        "product_version": product_version,
        "generated_at": datetime.now().isoformat(timespec="seconds"),
    }
    (dest_dir / "metadata.json").write_text(json.dumps(metadata, indent=2), encoding="utf-8")

    subprocess.run(["git", "-C", str(local_repo), "add", "."], check=True)
    commit_msg = f"report({persona}): {date_stamp} v{product_version} [{env_name}]"
    commit_result = subprocess.run(
        ["git", "-C", str(local_repo), "commit", "-m", commit_msg],
        capture_output=True,
        text=True,
    )
    if commit_result.returncode == 0:
        subprocess.run(["git", "-C", str(local_repo), "push"], check=True)
        print(f"Reports pushed → {reports_repo_url}  folder: {dest_dir.relative_to(local_repo)}")
    else:
        print("INFO: Nothing new to commit to reports repo.")

    return dest_dir


def resolve_feature(project_root, persona, feature=None):
    """Absolute path of the requested feature (name or path), or the persona default."""
    if not feature:
        return str(project_root / FEATURE_BY_PERSONA[persona])
    requested = Path(feature)
    candidates = [requested, project_root / requested, project_root / "features" / requested]
    if requested.suffix != ".feature":
        candidates += [project_root / "features" / f"{feature}.feature"]
    for candidate in candidates:
        if candidate.is_file():
            return str(candidate.resolve())
    raise FileNotFoundError(f"Feature file not found: {feature}")


def make_run_key(persona, feature_path=None, scenario=None):
    """Folder-safe name so each feature/scenario gets its own reports.

    A run of the persona's default feature keeps the plain persona name.
    """
    if not feature_path:
        return persona
    key = f"{persona}-{Path(feature_path).stem}"
    if scenario:
        key += "-" + re.sub(r"[^A-Za-z0-9._-]+", "_", scenario).strip("_")[:50]
    return re.sub(r"[^A-Za-z0-9._-]+", "_", key)


def run_persona(persona, extra_exclude_tags=None, product_version="unknown", feature=None, scenario=None):
    project_root = Path(__file__).resolve().parent.parent
    try:
        feature_path = resolve_feature(project_root, persona, feature)
    except FileNotFoundError as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 1
    run_key = make_run_key(persona, feature_path if feature else None, scenario)
    results_dir = project_root / "reports" / f"allure-results-{run_key}"
    report_dir = project_root / "reports" / f"allure-report-{run_key}"
    output_pdf = report_dir / f"allure-report-{run_key}-full.pdf"
    dashboard = project_root / "reports" / "html-report" / f"{run_key}-executive-dashboard.html"

    allure_exe = find_allure_executable()
    if not allure_exe:
        print("ERROR: Allure CLI not found. Install Allure and Java, or set ALLURE_HOME.", file=sys.stderr)
        return 1
    try:
        env = report_environment()
    except RuntimeError as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 1
    try:
        subprocess.run(
            [allure_exe, "--version"], env=env, cwd=project_root,
            check=True, capture_output=True, text=True, shell=os.name == "nt",
        )
    except (OSError, subprocess.CalledProcessError) as error:
        detail = getattr(error, "stderr", None) or str(error)
        print(f"ERROR: Allure could not start: {detail.strip()}", file=sys.stderr)
        return 1

    if results_dir.exists():
        shutil.rmtree(results_dir)
    results_dir.mkdir(parents=True, exist_ok=True)
    report_dir.mkdir(parents=True, exist_ok=True)

    env["PERSONA"] = persona
    env_name = env.get("ENV", "qa")
    resolved_product_version = product_version or env.get("PRODUCT_VERSION") or "unknown"
    env["PRODUCT_VERSION"] = resolved_product_version

    behave_cmd = [
        sys.executable,
        "-m",
        "behave",
        feature_path,
        "-f",
        "pretty",
        "-o",
        "-",
        "-f",
        "allure_behave.formatter:AllureFormatter",
        "-o",
        str(results_dir),
    ]

    excluded_tags = list(EXCLUDE_TAGS_BY_PERSONA.get(persona, []))
    if extra_exclude_tags:
        excluded_tags.extend(t for t in extra_exclude_tags if t not in excluded_tags)
    for tag in excluded_tags:
        behave_cmd.extend(["--tags", f"~@{tag}"])
    if scenario:
        # Behave treats --name as a regex; match the scenario name exactly.
        behave_cmd.extend(["--name", f"^{re.escape(scenario)}$"])

    print(f"Running {persona} scenarios from {feature_path}"
          + (f" | scenario: {scenario}" if scenario else ""))
    behave_result = subprocess.run(behave_cmd, env=env, cwd=project_root)
    print(f"Behave exit code: {behave_result.returncode}")

    if not any(results_dir.glob("*-result.json")):
        print("ERROR: No scenario results were produced; check the Behave output above. "
              "Existing reports were not replaced.", file=sys.stderr)
        return behave_result.returncode or 1

    write_allure_environment_file(results_dir, run_key, env_name, resolved_product_version)

    dashboard_cmd = [
        sys.executable, "-m", "utils.executive_report",
        str(results_dir), str(dashboard),
    ]
    subprocess.run(dashboard_cmd, check=True, env=env, cwd=project_root)

    allure_cmd = [
        allure_exe,
        "generate",
        str(results_dir),
        "-o",
        str(report_dir),
        "--clean",
        "--single-file",
    ]

    subprocess.run(allure_cmd, check=True, shell=os.name == "nt", env=env, cwd=project_root)

    pdf_cmd = [
        sys.executable,
        str(project_root / "scripts" / "generate_persona_pdf.py"),
        "--persona",
        persona,
        "--feature",
        feature_path,
        "--results",
        str(results_dir),
        "--output",
        str(output_pdf),
        "--product-version",
        resolved_product_version,
    ]
    if excluded_tags:
        pdf_cmd.extend(["--exclude-tags", ",".join(excluded_tags)])
    if scenario:
        pdf_cmd.extend(["--scenario", scenario])
    subprocess.run(pdf_cmd, check=True, env=env)

    dest = push_to_reports_repo(
        persona=run_key,
        env_name=env_name,
        product_version=resolved_product_version,
        report_dir=report_dir,
        output_pdf=output_pdf,
    )

    print(f"HTML report: {report_dir / 'index.html'}")
    print(f"PDF report:  {output_pdf}")
    print(f"Executive dashboard: {dashboard}")
    if dest:
        print(f"Reports repo folder: {dest}")

    return behave_result.returncode


def main():
    parser = argparse.ArgumentParser(description="Run persona-wise tests and generate reports")
    parser.add_argument("--persona", required=True, choices=sorted(FEATURE_BY_PERSONA))
    group = parser.add_mutually_exclusive_group()
    group.add_argument(
        "--feature",
        help="Feature file name or path to run instead of the persona default "
             "(e.g. student_HPS.feature)",
    )
    group.add_argument(
        "--all-features",
        action="store_true",
        help="Run every feature of the persona one after another, each with its own reports",
    )
    parser.add_argument(
        "--scenario",
        help="Exact scenario name to run within the feature",
    )
    parser.add_argument(
        "--exclude-tags",
        nargs="+",
        default=[],
        metavar="TAG",
        help="Additional Behave tags to exclude (e.g. --exclude-tags faculty_only)",
    )
    parser.add_argument(
        "--product-version",
        default=os.getenv("PRODUCT_VERSION", "unknown"),
        help="Product version for metadata and archive folder naming",
    )
    args = parser.parse_args()

    if args.all_features and args.scenario:
        parser.error("--scenario can only be used with --feature")

    features = FEATURES_BY_PERSONA[args.persona] if args.all_features else [args.feature]
    outcomes = []
    for feature in features:
        code = run_persona(
            args.persona,
            extra_exclude_tags=args.exclude_tags,
            product_version=args.product_version,
            feature=feature,
            scenario=args.scenario,
        )
        outcomes.append((feature or FEATURE_BY_PERSONA[args.persona], code))

    if len(outcomes) > 1:
        print("\n=========== FEATURE SUMMARY ===========")
        for feature, code in outcomes:
            print(f"  {Path(feature).name:<45} {'PASSED' if code == 0 else 'FAILED'}")
    sys.exit(0 if all(code == 0 for _, code in outcomes) else 1)


if __name__ == "__main__":
    main()
