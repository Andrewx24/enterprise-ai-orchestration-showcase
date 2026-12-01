"""Governed multi-agent research example with handoffs, evaluation, and audit log.

Demonstrates enterprise patterns: least-privilege tools, evaluation, and auditability.
"""

from dataclasses import dataclass, field
from typing import List, Dict, Any
import json

@dataclass
class AuditEntry:
    step: str
    agent: str
    action: str
    details: Dict[str, Any]

audit_log: List[AuditEntry] = []

def log(step: str, agent: str, action: str, details: dict):
    entry = AuditEntry(step, agent, action, details)
    audit_log.append(entry)
    print(f"[AUDIT] {agent}: {action}")

class Specialist:
    def __init__(self, name: str, allowed_tools: List[str]):
        self.name = name
        self.allowed_tools = allowed_tools

    def run(self, task: str) -> str:
        log("execute", self.name, "run", {"task": task, "tools": self.allowed_tools})
        return f"{self.name} result for: {task}"

class Supervisor:
    def __init__(self):
        self.specialists = {
            "market": Specialist("MarketAgent", ["market_data"]),
            "risk": Specialist("RiskAgent", ["risk_model"]),
        }

    def research(self, query: str) -> Dict:
        log("start", "Supervisor", "decompose", {"query": query})
        results = {}
        for key, agent in self.specialists.items():
            results[key] = agent.run(query)
        log("complete", "Supervisor", "synthesize", {"results": list(results.keys())})
        return results

def evaluate(results: Dict, expected_keys: List[str]) -> dict:
    present = all(k in results for k in expected_keys)
    return {"coverage": 1.0 if present else 0.0, "agents_used": list(results.keys())}

if __name__ == "__main__":
    supervisor = Supervisor()
    output = supervisor.research("Evaluate risk for ticker XYZ")
    score = evaluate(output, ["market", "risk"])
    print("\nResults:", output)
    print("Evaluation:", score)
    print("\nAudit log:")
    for entry in audit_log:
        print(f"  - {entry.agent}: {entry.action}")
