---
title: "Resource and time limits"
part: "Part 3: Building blocks"
order: 12
source: "e2b Python SDK 2.x: Sandbox.create, commands.run, set_timeout"
---

# Resource and time limits

*Cap CPU, memory, disk and wall-clock time.*

> **In simple words:** Resource limits set a maximum for CPU, memory and running time. When a sandbox goes over a limit, it is slowed down or stopped.
>
> **Example:** A sandbox gets 2 CPUs, 2 GB of memory and 10 minutes. If the agent's code gets stuck in an endless loop, it is stopped after 10 minutes.

![Resource and time limits diagram](../diagrams/12-resource-and-time-limits.svg)

**Think of it:** A pre-paid meter on every room.

**Why it helps:** Contains fork bombs, infinite loops and crypto-mining.

**Watch out:** Too-tight limits make real tasks fail mysteriously.

## Key facts

| Fact | Meaning |
|---|---|
| vCPU | per sandbox |
| Memory | hard cap, OOM kill |
| Timeout | auto-kill after N seconds |
| Idle | auto-stop when quiet |

## How it works

1. Set CPU and memory at creation
2. Set a hard timeout for the whole sandbox
3. Set per-command timeouts too
4. Record usage per user for budgets

## Code: `limits.py`

```python
from e2b import Sandbox

sbx = Sandbox.create(
    timeout=600,        # whole sandbox lives at most 10 minutes
    cpu_count=2,
    memory_mb=2048,
)
# Per-command limit (seconds)
result = sbx.commands.run("python3 heavy_task.py", timeout=120)

sbx.set_timeout(900)    # extend if the task legitimately needs more
sbx.kill()
```

File: [`code/12-resource-and-time-limits/limits.py`](../code/12-resource-and-time-limits/limits.py)

## Expert tips

- Measure real tasks, then add headroom.
- Use idle auto-stop to save cost.
- Surface limit errors clearly to the agent.

## Common mistakes

- No timeout at all.
- One size for every task.
- Silent kills the agent cannot explain.

## Interview question

**Why both sandbox and command timeouts?**

The sandbox timeout bounds total cost; command timeouts stop one hung step without losing the session.

---
Source: e2b Python SDK 2.x: Sandbox.create, commands.run, set_timeout
