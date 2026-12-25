---
title: "Default-deny network egress"
part: "Part 3: Building blocks"
order: 11
source: "Modal docs: Sandbox networking; modal Python SDK (Sandbox.create)"
---

# Default-deny network egress

*No outbound traffic unless it is on the list.*

> **In simple words:** Default-deny egress means the sandbox cannot connect to the internet unless a destination is explicitly allowed. You add only the sites the task needs.
>
> **Example:** A sandbox may reach the Python package site to install pandas, but every other address is blocked, so stolen data cannot be uploaded anywhere.

![Default-deny network egress diagram](../diagrams/11-default-deny-network-egress.svg)

**Think of it:** A building with one guarded exit and a guest list.

**Why it helps:** Stops exfiltration and reverse shells even after injection.

**Watch out:** Allowing a whole cloud domain can still allow exfiltration.

## Key facts

| Fact | Meaning |
|---|---|
| Deny all | start here |
| Allowlist | domains or CIDRs |
| Proxy | inspect and log |
| Per task | different lists per job |

## How it works

1. Create the sandbox with internet off
2. Add only the domains the task needs
3. Route through a logging proxy if possible
4. Alert on blocked attempts

## Code: `egress.py`

```python
import modal

app = modal.App.lookup("agent-sandboxes", create_if_missing=True)

# Fully offline sandbox
offline = modal.Sandbox.create(app=app, block_network=True)

# Only selected networks reachable
limited = modal.Sandbox.create(
    app=app,
    cidr_allowlist=["151.101.0.0/16"],   # example range for a package mirror
)
print(limited.exec("python3", "-c", "print('ok')").stdout.read())
offline.terminate(); limited.terminate()
```

File: [`code/11-default-deny-network-egress/egress.py`](../code/11-default-deny-network-egress/egress.py)

## Expert tips

- Allow package mirrors, not the whole internet.
- Use separate lists for install and run phases.
- Review blocked logs: they show attacks.

## Common mistakes

- Internet on by default.
- Allowing storage domains anyone can write to.
- No logs of denied requests.

## Interview question

**Why default-deny egress?**

Even a fooled agent cannot send data out or open a remote shell if the network will not let it.

---
Source: Modal docs: Sandbox networking; modal Python SDK (Sandbox.create)
