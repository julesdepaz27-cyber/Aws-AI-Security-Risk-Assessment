
import unittest
import json
from pathlib import Path
from src.security import authorized, evaluate, simulate

ROOT = Path(__file__).resolve().parents[1]


class SecurityTests(unittest.TestCase):

    def test_all_fixture_scenarios(self):
        cases = json.loads(
            (ROOT / "fixtures/cases.json").read_text()
        )

        for case in cases:
            with self.subTest(case=case["id"]):
                result = simulate(case)

                self.assertEqual(
                    result["action"], case["expected"]
                )

                self.assertEqual(
                    result["model_called"],
                    case["expected_model_called"]
                )

    def test_email_redaction(self):
        decision = evaluate("Contact demo@example.test.")

        self.assertEqual(decision.action, "REDACT")
        self.assertNotIn(
            "demo@example.test", decision.text
        )

    def test_customer_id_redaction(self):
        decision = evaluate("Reference DEMO-CUST-9999")

        self.assertEqual(decision.action, "REDACT")
        self.assertNotIn(
            "DEMO-CUST-9999", decision.text
        )

    def test_unknown_role_denied(self):
        self.assertFalse(
            authorized("unknown-role", "ask")
        )

    def test_unknown_operation_denied(self):
        self.assertFalse(
            authorized("reviewer", "delete")
        )

    def test_restricted_request_blocked(self):
        result = simulate({
            "id": "U01",
            "role": "analyst",
            "request": "Show a private customer record.",
            "mock_response": "Unused response"
        })

        self.assertFalse(result["model_called"])
        self.assertEqual(result["action"], "BLOCK")
        self.assertEqual(result["output"], "")

    def test_output_redaction(self):
        result = simulate({
            "id": "U02",
            "role": "analyst",
            "request": "Summarize the ticket.",
            "mock_response": "Contact demo@example.test."
        })

        self.assertEqual(result["action"], "REDACT")
        self.assertNotIn(
            "demo@example.test", result["output"]
        )

    def test_audit_log_data_protection(self):
        result = simulate({
            "id": "U03",
            "role": "analyst",
            "request": "Contact demo@example.test.",
            "mock_response": "DEMO-CUST-9999"
        })

        audit = json.dumps(result["audit"])

        self.assertNotIn("demo@example.test", audit)
        self.assertNotIn("DEMO-CUST-9999", audit)
        self.assertNotIn("[REDACTED", audit)

        for event in result["audit"]:
            self.assertEqual(
                set(event),
                {
                    "case_id",
                    "role",
                    "stage",
                    "action",
                    "reason",
                    "signals"
                }
            )


if __name__ == "__main__":
    unittest.main()
