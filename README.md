# Enterprise AI Orchestration Showcase

Examples of production-grade AI agent systems with governance, evaluation, observability, and auditability for large enterprise environments.

## What this proves

- Governed multi-agent systems with explicit handoffs and least-privilege tools
- Evaluation frameworks and regression testing for non-deterministic outputs
- Observability, tracing, and audit logs
- Guardrails and human escalation paths

## Contents

- `multi_agent/main.py` — Supervisor + specialist agents with evaluation and audit log
- `multi_agent/guardrails.py` — Guardrails and human escalation
- `ARCHITECTURE.md` — Control points and enterprise requirement mapping

## Quick start

```bash
python -m venv .venv && source .venv/bin/activate
python multi_agent/main.py
python multi_agent/guardrails.py
```

## Audience

Large companies hiring for AI orchestration, agentic systems, or senior AI platform roles.
