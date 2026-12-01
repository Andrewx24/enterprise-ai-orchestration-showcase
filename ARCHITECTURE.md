# Architecture & Governance

## Control points

1. **Tool access** — Each specialist agent is given an explicit allow-list of tools (least privilege).
2. **Handoff contracts** — Supervisor and specialists exchange structured state. No free-form side channels.
3. **Evaluation** — Every research run can be scored against expected coverage and policy checks.
4. **Audit log** — Every agent step, tool call, and decision is recorded and exportable.
5. **Guardrails** — High-impact or low-quality outputs are rejected or escalated to a human.

## Mapping to enterprise requirements

| Requirement              | How it is addressed                  |
|--------------------------|--------------------------------------|
| Auditability             | Full audit log of agent actions      |
| Least privilege          | Per-agent tool allow-lists           |
| Evaluation / regression  | Scoring harness on labeled examples  |
| Human control            | Escalation path for high-risk output |
| Observability            | Step-level traces + cost/latency     |

See `multi_agent/main.py` for the runnable version and `multi_agent/guardrails.py` for the escalation pattern.
