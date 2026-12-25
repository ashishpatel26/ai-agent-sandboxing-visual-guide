---
title: "Session lifecycle"
part: "Part 3: Building blocks"
order: 15
source: "E2B docs: sandbox persistence (pause and resume); e2b SDK 2.x"
---

# Session lifecycle

*Create, pause, resume, expire — and always clean up.*

> **In simple words:** A sandbox goes through stages: created, running, paused, resumed and deleted. Pausing saves its files and memory so it can continue later without paying for running time.
>
> **Example:** A user stops chatting for an hour. The sandbox is paused. When the user returns, it is resumed with the same files and variables.

![Session lifecycle diagram](../diagrams/15-session-lifecycle.svg)

**Think of it:** A laptop you close instead of shutting down.

**Why it helps:** Stateful agents without paying for idle time.

**Watch out:** Paused sandboxes still hold data; set retention.

## Key facts

| Fact | Meaning |
|---|---|
| Pause | saves filesystem and memory |
| Connect | resume by sandbox ID |
| Retention | limit how long paused |
| Kill | destroy everything |

## How it works

1. Create a sandbox per user session
2. Pause when the user goes quiet
3. Connect by ID when they return
4. Kill on logout or after retention ends

## Code: `lifecycle.py`

```python
from e2b import Sandbox

sbx = Sandbox.create(timeout=900)
sbx.commands.run("echo step-1 > /tmp/progress")
sandbox_id = sbx.sandbox_id
sbx.pause()                        # saves filesystem and memory

# ...later, maybe from another process
sbx = Sandbox.connect(sandbox_id)  # resumes the paused sandbox
print(sbx.commands.run("cat /tmp/progress").stdout)
sbx.kill()
```

File: [`code/15-session-lifecycle/lifecycle.py`](../code/15-session-lifecycle/lifecycle.py)

## Expert tips

- Store sandbox IDs with the user session.
- Set paused retention to match your data policy.
- Measure resume time; it is often slower than create.

## Common mistakes

- Leaving sandboxes running overnight.
- Losing sandbox IDs, so they can never be cleaned up.
- No retention limit on paused data.

## Interview question

**Pause vs snapshot?**

Pause saves one sandbox to resume later; a snapshot is a template many new sandboxes can start from.

---
Source: E2B docs: sandbox persistence (pause and resume); e2b SDK 2.x
