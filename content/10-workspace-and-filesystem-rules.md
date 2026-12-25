---
title: "Workspace and filesystem rules"
part: "Part 3: Building blocks"
order: 10
source: "E2B docs: filesystem read and write"
---

# Workspace and filesystem rules

*The agent may read and write its workspace, nothing else.*

> **In simple words:** The agent should only read and write files in one folder, its workspace. Files are copied in at the start and results are copied out at the end. Everything else on the system is off limits.
>
> **Example:** You upload data.csv into /home/user/work, the agent analyses it there, and you download report.txt from the same folder. The agent cannot read anything outside that folder.

![Workspace and filesystem rules diagram](../diagrams/10-workspace-and-filesystem-rules.svg)

**Think of it:** A desk with an in-tray and out-tray; the filing cabinets are locked.

**Why it helps:** Stops persistence tricks and data theft from host files.

**Watch out:** Config files like AGENT.md can carry injected instructions.

## Key facts

| Fact | Meaning |
|---|---|
| Workspace | only writable place |
| Read-only | inputs and root filesystem |
| Upload | copy files in explicitly |
| Download | copy results out |

## How it works

1. Create the sandbox with an empty workspace
2. Upload only the files the task needs
3. Agent works inside the workspace
4. Download results; destroy the sandbox

## Code: `workspace.py`

```python
from e2b import Sandbox

sbx = Sandbox.create()
# Copy in only what the task needs
sbx.files.write("/home/user/work/data.csv", open("data.csv").read())

sbx.commands.run("cd /home/user/work && python3 -c \"import csv; print(sum(1 for _ in open('data.csv')))\"")

# Copy results out explicitly, then destroy
report = sbx.files.read("/home/user/work/data.csv")
sbx.kill()
```

File: [`code/10-workspace-and-filesystem-rules/workspace.py`](../code/10-workspace-and-filesystem-rules/workspace.py)

## Expert tips

- Copy files in rather than mounting host folders.
- Scan outputs before trusting them.
- Treat repo config files as untrusted input.

## Common mistakes

- Mounting the home directory.
- Letting agents edit their own config or hooks.
- Keeping sandboxes alive with stale data.

## Interview question

**Why block reads outside the workspace?**

Reads of keys, tokens and other projects are how injected instructions steal data.

---
Source: E2B docs: filesystem read and write
