---
title: "What an agent sandbox is"
part: "Part 1: Why sandboxes"
order: 1
source: "E2B docs: docs.e2b.dev · e2b Python SDK 2.x"
---

# What an agent sandbox is

*A disposable computer the agent can break without hurting yours.*

> **In simple words:** An agent sandbox is a separate, isolated computer where an AI agent runs its code and commands. Anything the agent does stays inside it, so your own computer, files and accounts are not affected.
>
> **Example:** An agent writes a Python script to clean a CSV file. The script runs in a sandbox. If the script has a bug that deletes files, it only deletes files inside the sandbox.

![What an agent sandbox is diagram](../diagrams/01-what-an-agent-sandbox-is.svg)

**Think of it:** A test kitchen: experiments allowed, the main restaurant stays safe.

**Why it helps:** Agents can act, not just talk, with limited blast radius.

**Watch out:** A sandbox with open network and real secrets is not a sandbox.

## Key facts

| Fact | Meaning |
|---|---|
| Untrusted | all model-written code |
| Disposable | create, use, destroy |
| Bounded | CPU, memory, time, network |
| Audited | every action logged |

## How it works

1. Agent decides it needs to act
2. Platform creates an isolated sandbox
3. Agent runs code or commands inside
4. Results return; sandbox is destroyed or paused

## Code: `first_sandbox.py`

```python
from e2b import Sandbox            # pip install e2b

# Needs E2B_API_KEY in the environment
sandbox = Sandbox.create(timeout=300)          # seconds until auto-kill
result = sandbox.commands.run("uname -a && python3 --version")
print(result.stdout)
sandbox.kill()                                 # destroy it when done
```

File: [`code/01-what-an-agent-sandbox-is/first_sandbox.py`](../code/01-what-an-agent-sandbox-is/first_sandbox.py)

## Expert tips

- Treat every sandbox as hostile after use.
- Give it only the files the task needs.
- Start with network off; open only what is needed.

## Common mistakes

- Running generated code in your app process.
- Mounting your home folder into the sandbox.
- Long-lived sandboxes with admin credentials.

## Interview question

**Why do agents need sandboxes?**

They execute model-generated actions, which can be wrong or attacker-influenced; a sandbox contains the damage.

---
Source: E2B docs: docs.e2b.dev · e2b Python SDK 2.x
