---
title: "Hyper-V session sandboxes"
part: "Part 2: Isolation technology"
order: 9
source: "Microsoft Learn: Azure Container Apps dynamic sessions, code interpreter"
---

# Hyper-V session sandboxes

*Azure runs every session in its own Hyper-V boundary.*

> **In simple words:** Azure dynamic sessions run each session in its own Hyper-V virtual machine. Azure keeps a pool of ready sessions, so a new session is assigned in under a second. Idle sessions are deleted.
>
> **Example:** Your app sends code with identifier=user-42. Azure runs it in user-42's own session. A request for user-43 goes to a different, isolated session.

![Hyper-V session sandboxes diagram](../diagrams/09-hyper-v-session-sandboxes.svg)

**Think of it:** A row of sealed booths; each customer gets a fresh one.

**Why it helps:** Full VM isolation for hostile multi-tenant code.

**Watch out:** Each execution is time-limited; design jobs accordingly.

## Key facts

| Fact | Meaning |
|---|---|
| Hyper-V | per-session isolation |
| 220 s | max runtime per execution |
| 128 MB | max file upload |
| Pool | pre-warmed sessions |

## How it works

1. Create a session pool (code interpreter or custom container)
2. Call the pool with a session identifier
3. The pool assigns a ready Hyper-V session
4. Idle sessions are deleted after the cooldown

## Code: `execute.sh`

```bash
POOL="https://<REGION>.dynamicsessions.io/subscriptions/<SUB>/resourceGroups/<RG>/sessionPools/<POOL>"
TOKEN=$(az account get-access-token --resource https://dynamicsessions.io --query accessToken -o tsv)

curl -X POST "$POOL/executions?api-version=2025-10-02-preview&identifier=user-42" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"properties": {"codeInputType": "inline",
                      "executionType": "synchronous",
                      "code": "print(sum(range(10)))"}}'
```

File: [`code/09-hyper-v-session-sandboxes/execute.sh`](../code/09-hyper-v-session-sandboxes/execute.sh)

## Expert tips

- Use one identifier per user to keep their state.
- Enable network isolation for untrusted code.
- Split long jobs into steps under the time limit.

## Common mistakes

- Sharing one identifier across users.
- Uploading sensitive data to sessions of untrusted users.
- Ignoring the per-run time limit.

## Interview question

**What does the session identifier do?**

It routes calls to the same isolated session, so one user's state persists without seeing others'.

---
Source: Microsoft Learn: Azure Container Apps dynamic sessions, code interpreter
