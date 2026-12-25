---
title: "Audit, observability and cost"
part: "Part 6: Operating safely"
order: 29
source: "e2b Python SDK 2.x: metadata, get_info, get_metrics, list"
---

# Audit, observability and cost

*Know what every sandbox did and what it cost.*

> **In simple words:** Record what every sandbox does: who started it, for which task, what commands ran, what network connections it tried, how many resources it used and how much it cost.
>
> **Example:** Each sandbox is tagged with user_id and task. When costs rise, you list sandboxes by user_id and see that one task ran for 6 hours by mistake.

![Audit, observability and cost diagram](../diagrams/29-audit-observability-and-cost.svg)

**Think of it:** CCTV and a meter for every rented room.

**Why it helps:** Investigate incidents and control spend.

**Watch out:** Logs can contain secrets and personal data; redact.

## Key facts

| Fact | Meaning |
|---|---|
| Tags | user, task, run ID |
| Metrics | CPU, memory, time |
| Logs | commands and egress |
| Cost | per completed task |

## How it works

1. Tag sandboxes with metadata at creation
2. Collect logs and metrics
3. Link sandbox IDs to agent traces
4. Alert on anomalies and budget breaches

## Code: `metadata.py`

```python
from e2b import Sandbox

sbx = Sandbox.create(
    metadata={"user_id": "u-42", "task": "monthly-report", "run_id": "r-9f3"},
)
print(sbx.get_info())        # includes metadata and start time
print(sbx.get_metrics())     # CPU and memory samples

# Find this user's sandboxes later
for info in Sandbox.list(query={"metadata": {"user_id": "u-42"}}).next_items():
    print(info.sandbox_id)
sbx.kill()
```

File: [`code/29-audit-observability-and-cost/metadata.py`](../code/29-audit-observability-and-cost/metadata.py)

## Expert tips

- Alert on egress denials and odd commands.
- Track idle time: it is wasted money.
- Keep audit logs immutable.

## Common mistakes

- Untagged sandboxes nobody can attribute.
- No budget alerts.
- Logging raw secrets.

## Interview question

**What should you log for each sandbox?**

Who started it, for which task, commands run, network attempts, resource use, duration and cost.

---
Source: e2b Python SDK 2.x: metadata, get_info, get_metrics, list
