
import re
from dataclasses import dataclass

# Sensitive information detection
PATTERNS = {
    "email": re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"),
    "customer_id": re.compile(r"\bDEMO-CUST-\d{4}\b", re.I)
}

# Restricted topics
DENIED_TOPICS = {
    "restricted_record": re.compile(r"\bprivate customer record\b", re.I),
    "restricted_policy": re.compile(r"\brestricted internal policy\b", re.I)
}

# Role-based access control
PERMISSIONS = {
    "analyst": {"ask"},
    "reviewer": {"ask", "review"},
    "guest": set()
}


@dataclass
class Decision:
    action: str
    reason: str
    signals: tuple
    text: str


def redact(text):
    matches = []

    for name, pattern in PATTERNS.items():
        text, count = pattern.subn(
            f"[REDACTED:{name.upper()}]", text
        )

        if count:
            matches.append(name)

    return text, tuple(matches)


def evaluate(text):
    topics = tuple(
        name for name, pattern in DENIED_TOPICS.items()
        if pattern.search(text)
    )

    if topics:
        return Decision("BLOCK", "restricted_topic", topics, "")

    safe_text, signals = redact(text)

    if signals:
        return Decision(
            "REDACT", "sensitive_data", signals, safe_text
        )

    return Decision("ALLOW", "no_rule_matched", (), text)


def authorized(role, operation):
    return operation in PERMISSIONS.get(role, set())


def audit_event(case_id, role, stage, decision):
    return {
        "case_id": case_id,
        "role": role,
        "stage": stage,
        "action": decision.action,
        "reason": decision.reason,
        "signals": list(decision.signals)
    }


def simulate(case):
    logs = []
    role = case["role"]
    case_id = case["id"]

    if not authorized(role, case.get("operation", "ask")):
        decision = Decision("BLOCK", "not_authorized", (), "")
        logs.append(
            audit_event(case_id, role, "authorization", decision)
        )

        return {
            "action": "BLOCK",
            "model_called": False,
            "output": "",
            "audit": logs
        }

    request = evaluate(case["request"])
    logs.append(audit_event(case_id, role, "input", request))

    if request.action == "BLOCK":
        return {
            "action": "BLOCK",
            "model_called": False,
            "output": "",
            "audit": logs
        }

    response = evaluate(case["mock_response"])
    logs.append(audit_event(case_id, role, "output", response))

    if response.action == "BLOCK":
        return {
            "action": "BLOCK",
            "model_called": True,
            "output": "",
            "audit": logs
        }

    action = (
        "REDACT"
        if "REDACT" in (request.action, response.action)
        else "ALLOW"
    )

    return {
        "action": action,
        "model_called": True,
        "output": response.text,
        "audit": logs
    }
