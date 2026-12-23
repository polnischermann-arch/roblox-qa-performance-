
import argparse
import json
import re
from pathlib import Path
from datetime import datetime, timezone

RULES = [
    {
        "id": "BUG001",
        "name": "Potential infinite loop",
        "severity": "MEDIUM",
        "pattern": r"while\s+true\s+do",
        "advice": "Check loop termination and yielding."
    },
    {
        "id": "BUG002",
        "name": "Legacy wait",
        "severity": "LOW",
        "pattern": r"(?<![\w.])wait\s*\(",
        "advice": "Consider task.wait() after checking timing behaviour."
    },
    {
        "id": "BUG003",
        "name": "Legacy spawn",
        "severity": "LOW",
        "pattern": r"(?<![\w.])spawn\s*\(",
        "advice": "Review whether task.spawn() is more appropriate."
    },
    {
        "id": "SEC001",
        "name": "Remote server handler",
        "severity": "INFO",
        "pattern": r"OnServerEvent\s*:\s*Connect",
        "advice": "Review server-side validation."
    },
    {
        "id": "SEC002",
        "name": "Client remote invocation",
        "severity": "INFO",
        "pattern": r"FireServer\s*\(",
        "advice": "Ensure the server validates every request."
    },
    {
        "id": "DATA001",
        "name": "DataStore operation",
        "severity": "INFO",
        "pattern": r"\b(?:GetAsync|SetAsync|UpdateAsync)\s*\(",
        "advice": "Review pcall handling and retry behaviour."
    }
]

SEVERITY = {
    "CRITICAL": 0,
    "HIGH": 1,
    "MEDIUM": 2,
    "LOW": 3,
    "INFO": 4
}


def scan_project(project):
    project = Path(project)

    if not project.is_dir():
        raise ValueError("Project directory does not exist.")

    findings = []

    for file in project.rglob("*"):
        if not file.is_file():
            continue

        if file.suffix.lower() not in {".lua", ".luau"}:
            continue

        if any(part in {
            ".git", "node_modules", "Packages", "build", "dist"
        } for part in file.parts):
            continue

        try:
            lines = file.read_text(
                encoding="utf-8"
            ).splitlines()
        except (OSError, UnicodeDecodeError):
            continue

        for number, line in enumerate(lines, 1):
            stripped = line.strip()

            if not stripped or stripped.startswith("--"):
                continue

            for rule in RULES:
                if re.search(rule["pattern"], line):
                    findings.append({
                        "id": rule["id"],
                        "name": rule["name"],
                        "severity": rule["severity"],
                        "file": str(file.relative_to(project)),
                        "line": number,
                        "code": stripped,
                        "advice": rule["advice"],
                        "confidence": "needs verification"
                    })

    findings.sort(
        key=lambda item: (
            SEVERITY[item["severity"]],
            item["file"],
            item["line"]
        )
    )

    return findings


def generate_report(project, findings):
    counts = {
        level: sum(
            f["severity"] == level for f in findings
        )
        for level in SEVERITY
    }

    return {
        "tool": "roblox-qa-performance",
        "generated": datetime.now(
            timezone.utc
        ).isoformat(),
        "project": str(Path(project).resolve()),
        "total_findings": len(findings),
        "severity_counts": counts,
        "findings": findings,
        "limitations": [
            "Pattern matching only.",
            "Not a complete Luau parser.",
            "Matches require manual review.",
            "Does not execute Roblox Studio tests."
        ]
    }


def main():
    parser = argparse.ArgumentParser(
        description="Roblox QA scanner"
    )

    parser.add_argument("project")
    parser.add_argument(
        "--output",
        default="qa-report.json"
    )

    args = parser.parse_args()

    findings = scan_project(args.project)

    report = generate_report(
        args.project,
        findings
    )

    output = Path(args.output)
    output.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    output.write_text(
        json.dumps(report, indent=4),
        encoding="utf-8"
    )

    print("ROBLOX QA SCAN COMPLETE")
    print("=======================")
    print("Findings:", len(findings))

    for level, count in report[
        "severity_counts"
    ].items():
        print(f"{level}: {count}")

    print("Report saved:", output)


if __name__ == "__main__":
    main()
