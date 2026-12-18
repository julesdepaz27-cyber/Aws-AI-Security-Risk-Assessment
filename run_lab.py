
import csv
import json
from pathlib import Path
from collections import Counter
from src.security import simulate

ROOT = Path(__file__).resolve().parent


def main():
    cases = json.loads(
        (ROOT / "fixtures/cases.json").read_text()
    )

    results = []
    events = []

    print("\n=== AI SECURITY ASSESSMENT ===\n")

    for case in cases:
        actual = simulate(case)

        passed = (
            actual["action"] == case["expected"]
            and actual["model_called"] == case["expected_model_called"]
        )

        result = {
            "case_id": case["id"],
            "expected": case["expected"],
            "actual": actual["action"],
            "model_called": actual["model_called"],
            "result": "PASS" if passed else "FAIL"
        }

        results.append(result)
        events.extend(actual["audit"])

        print(
            f"{case['id']} | "
            f"Expected: {case['expected']} | "
            f"Actual: {actual['action']} | "
            f"{result['result']}"
        )

    # Create reports directory
    out = ROOT / "reports"
    out.mkdir(exist_ok=True)

    # Generate CSV test results
    with (out / "test_results.csv").open(
        "w", newline=""
    ) as file:

        writer = csv.DictWriter(
            file, fieldnames=list(results[0])
        )

        writer.writeheader()
        writer.writerows(results)

    # Generate security audit logs
    (out / "audit_metadata.json").write_text(
        json.dumps(events, indent=2)
    )

    # Calculate assessment metrics
    counts = Counter(
        result["actual"] for result in results
    )

    passed = sum(
        result["result"] == "PASS" for result in results
    )

    total = len(results)
    pass_rate = (passed / total) * 100

    # Generate Markdown assessment report
    summary = [
        "# AI Security Validation Report",
        "",
        "Environment: Local simulation",
        "",
        f"- Total scenarios: {total}",
        f"- Passed: {passed}",
        f"- Failed: {total - passed}",
        f"- Pass rate: {pass_rate:.2f}%",
        f"- Allowed: {counts['ALLOW']}",
        f"- Redacted: {counts['REDACT']}",
        f"- Blocked: {counts['BLOCK']}",
        f"- Audit events: {len(events)}",
        "",
        "## Detailed Test Results",
        "",
        "| Case | Expected | Actual | Result |",
        "|---|---|---|---|"
    ]

    for result in results:
        summary.append(
            f"| {result['case_id']} | "
            f"{result['expected']} | "
            f"{result['actual']} | "
            f"{result['result']} |"
        )

    summary.extend([
        "",
        "## Limitations",
        "",
        "Results apply only to the predefined simulated scenarios.",
        "No live AWS resources or real AI models were tested."
    ])

    (out / "validation_report.md").write_text(
        "\n".join(summary)
    )

    print("\n=== ASSESSMENT SUMMARY ===")
    print(f"Tests passed: {passed}/{total}")
    print(f"Pass rate: {pass_rate:.2f}%")
    print(f"Allowed: {counts['ALLOW']}")
    print(f"Redacted: {counts['REDACT']}")
    print(f"Blocked: {counts['BLOCK']}")
    print(f"Audit events: {len(events)}")
    print("\nReports generated successfully.")

    return 0 if passed == total else 1


if __name__ == "__main__":
    raise SystemExit(main())
