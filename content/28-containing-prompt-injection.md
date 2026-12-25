---
title: "Containing prompt injection"
part: "Part 6: Operating safely"
order: 28
source: "NVIDIA AI Red Team: practical sandboxing guidance (2026)"
---

# Containing prompt injection

*Assume the model is fooled; limit what it can then do.*

> **In simple words:** Prompt injection is when hidden instructions in content trick the agent. You cannot fully prevent it, so you limit the damage: isolate the sandbox, block network access, keep secrets out and require approval for risky actions.
>
> **Example:** A web page contains hidden text telling the agent to upload files. The agent tries, but the network is blocked and there are no secrets inside, so nothing is lost.

![Containing prompt injection diagram](../diagrams/28-containing-prompt-injection.svg)

**Think of it:** You cannot stop every con artist; you can lock the safe.

**Why it helps:** Attacks fail even when the model is tricked.

**Watch out:** Filters and classifiers alone are routinely bypassed.

## Key facts

| Fact | Meaning |
|---|---|
| Workspace | only files allowed |
| Egress | default deny |
| Secrets | outside the sandbox |
| Approval | per action, not per session |

## How it works

1. Isolate the kernel (microVM, Kata or VM)
2. Block reads and writes outside the workspace
3. Default-deny network
4. Require approval for actions that break isolation

## Expert checklist

- [ ] Kernel isolation: microVM, Kata or VM
- [ ] No writes or reads outside the workspace
- [ ] Default-deny egress with allowlists
- [ ] Secrets injected outside the sandbox
- [ ] Per-action approval for exceptions

## Expert tips

- "Allow once" should mean once, not forever.
- Re-create sandboxes often to clear persistence.
- Log and review blocked actions.

## Common mistakes

- Trusting a "safe" system prompt.
- Approve-once, run-many permissions.
- Long-lived sandboxes that collect state.

## Interview question

**Where should injection defences live?**

Outside the model: isolation, network policy, secret handling and approvals that hold even if the model obeys an attacker.

---
Source: NVIDIA AI Red Team: practical sandboxing guidance (2026)
