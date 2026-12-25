---
title: "The isolation ladder"
part: "Part 1: Why sandboxes"
order: 3
source: "Provider docs: E2B, Modal, Vercel, Azure Container Apps, GKE Agent Sandbox"
---

# The isolation ladder

*Each step up adds a stronger wall between agent and host.*

> **In simple words:** Isolation comes in levels. A normal process shares everything with the host. A container shares the host's kernel. gVisor adds its own software kernel in between. A microVM and a full VM each have their own real kernel. Higher levels are safer but use more resources.
>
> **Example:** Code you wrote yourself can run in a container. Code written by an AI for an unknown user should run in gVisor or a microVM.

![The isolation ladder diagram](../diagrams/03-the-isolation-ladder.svg)

**Think of it:** A curtain, a wall, a locked room, a separate building.

**Why it helps:** Match the wall to how untrusted the code is.

**Watch out:** Plain containers share the host kernel: one bug can escape.

## Key facts

| Fact | Meaning |
|---|---|
| Container | shared host kernel |
| gVisor | Modal, Google Agent Sandbox |
| microVM | E2B, Vercel, AgentCore |
| Hyper-V | Azure dynamic sessions |

## How it works

1. Classify the code: yours, users', or model-written
2. Pick the lowest rung that is safe for it
3. Add network and file controls on top
4. Review when the threat changes

## Expert checklist

- [ ] Trusted code: container is fine
- [ ] User or model code: gVisor or microVM
- [ ] Hostile multi-tenant: microVM or VM
- [ ] Always: default-deny network
- [ ] Always: no long-lived secrets inside

## Expert tips

- Model-written code: gVisor or microVM minimum.
- Use plain containers only for code you wrote.
- Stack controls; isolation is one layer.

## Common mistakes

- Assuming Docker defaults are a security boundary.
- Using full VMs where speed matters and microVMs suffice.
- Ignoring the network once isolated.

## Interview question

**Container vs microVM?**

A container shares the host kernel; a microVM runs its own kernel behind a hardware virtualisation boundary.

---
Source: Provider docs: E2B, Modal, Vercel, Azure Container Apps, GKE Agent Sandbox
