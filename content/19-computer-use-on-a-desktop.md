---
title: "Computer use on a desktop"
part: "Part 4: What agents do inside"
order: 19
source: "E2B Desktop, Daytona computer_use, Google Agent Sandbox computer use (provider docs)"
---

# Computer use on a desktop

*Agents click and type on a full virtual desktop.*

> **In simple words:** Computer use means the agent controls a full desktop by looking at screenshots and sending mouse clicks and key presses. It is used when there is no API or web automation option.
>
> **Example:** The agent opens an old desktop accounting app, types an invoice number into a form and reads the result from the screen. A person approves before it clicks Submit.

![Computer use on a desktop diagram](../diagrams/19-computer-use-on-a-desktop.svg)

**Think of it:** Remote desktop support, but the helper is an AI.

**Why it helps:** Automates legacy desktop apps with no API.

**Watch out:** Slow and error-prone; keep humans close.

## Key facts

| Fact | Meaning |
|---|---|
| Loop | screenshot → action |
| Desktop | Linux GUI in a VM |
| Approval | for submits and payments |
| Audit | screenshots logged |

## How it works

1. Start a sandbox with a desktop environment
2. Agent takes a screenshot
3. Model chooses a click or keystroke
4. Repeat; pause for approval on risky actions

## Expert checklist

- [ ] Use API → browser → desktop, in that order
- [ ] Desktop inside a microVM or VM
- [ ] Approval for submit, pay, delete
- [ ] Step and time limits
- [ ] Screenshots retained for audit

## Expert tips

- Use the smallest screen that works.
- Set step limits per task.
- Keep screenshots for audit, with privacy rules.

## Common mistakes

- Unattended computer use on real accounts.
- No step limit.
- Desktop sessions with saved credentials.

## Interview question

**When is computer use the right choice?**

Only when no API or browser automation works, and with human approval for consequential steps.

---
Source: E2B Desktop, Daytona computer_use, Google Agent Sandbox computer use (provider docs)
