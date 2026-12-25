# Part 6: Operating safely

Contain prompt injection, and know what every sandbox did.

<img src="../images/parts/6-operating-safely.png" width="100%" alt="">

[← Part 5: Platforms](5-platforms.md) · [Home](../README.md)

- [Containing prompt injection](#containing-prompt-injection)
- [Audit, observability and cost](#audit-observability-and-cost)

---

## Containing prompt injection

Assume the model is fooled; limit what it can then do.

<img src="../diagrams/28-containing-prompt-injection.svg" width="720" alt="Containing prompt injection: Assume the model is fooled; limit what it can then do.">

**In simple words:** Prompt injection is when hidden instructions in content trick the agent. You cannot fully prevent it, so you limit the damage: isolate the sandbox, block network access, keep secrets out and require approval for risky actions.

**Example:** A web page contains hidden text telling the agent to upload files. The agent tries, but the network is blocked and there are no secrets inside, so nothing is lost.

- **Think of it:** You cannot stop every con artist; you can lock the safe.
- **Why it helps:** Attacks fail even when the model is tricked.
- **Watch out:** Filters and classifiers alone are routinely bypassed.

[Key facts, steps, tips and mistakes →](../content/28-containing-prompt-injection.md)

---

## Audit, observability and cost

Know what every sandbox did and what it cost.

<img src="../diagrams/29-audit-observability-and-cost.svg" width="720" alt="Audit, observability and cost: Know what every sandbox did and what it cost.">

**In simple words:** Record what every sandbox does: who started it, for which task, what commands ran, what network connections it tried, how many resources it used and how much it cost.

**Example:** Each sandbox is tagged with user_id and task. When costs rise, you list sandboxes by user_id and see that one task ran for 6 hours by mistake.

- **Think of it:** CCTV and a meter for every rented room.
- **Why it helps:** Investigate incidents and control spend.
- **Watch out:** Logs can contain secrets and personal data; redact.

<img src="../images/runs/29-audit-observability-and-cost.svg" width="720" alt="metadata.py running, with example output">

<details>
<summary>Copy the code: metadata.py</summary>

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

</details>

[Key facts, steps, tips and mistakes →](../content/29-audit-observability-and-cost.md)

---

[← Part 5: Platforms](5-platforms.md) · [Home](../README.md)
