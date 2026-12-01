"""Guardrails and human escalation for enterprise agent systems."""

from typing import Optional

class GuardrailResult:
    def __init__(self, allowed: bool, reason: str, requires_human: bool = False):
        self.allowed = allowed
        self.reason = reason
        self.requires_human = requires_human

def check_output(output: str, risk_threshold: float = 0.7) -> GuardrailResult:
    """Simple content and risk guardrail."""
    if "execute trade" in output.lower() or "transfer funds" in output.lower():
        return GuardrailResult(False, "High-impact action requires human approval", requires_human=True)
    if len(output) < 10:
        return GuardrailResult(False, "Output too short — likely incomplete")
    return GuardrailResult(True, "Passed basic checks")

def escalate_to_human(proposal: str) -> str:
    print(f"\n[ESCALATION] Human review required for: {proposal}")
    # In a real system this would pause and wait for UI approval
    return "approved_with_notes"

if __name__ == "__main__":
    safe = check_output("Market volatility is moderate. Recommend monitoring.")
    print("Safe output:", safe.allowed, safe.reason)

    risky = check_output("Execute trade of 10,000 shares immediately.")
    print("Risky output:", risky.allowed, risky.reason, "Human required:", risky.requires_human)
    if risky.requires_human:
        escalate_to_human(risky.reason)
