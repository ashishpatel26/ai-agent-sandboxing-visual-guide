---
title: "Azure: dynamic sessions and hosted agents"
part: "Part 5: Platforms"
order: 24
source: "Microsoft Learn: dynamic sessions code interpreter (REST)"
---

# Azure: dynamic sessions and hosted agents

*Hyper-V sessions for code; VM-isolated sandboxes for agents.*

> **In simple words:** Azure offers two options: dynamic sessions for running code in Hyper-V sessions, and Foundry hosted agents where each agent session runs in its own isolated sandbox.
>
> **Example:** A web app sends user code to a code interpreter session pool. Each user gets a separate session, and idle sessions are removed automatically.

![Azure: dynamic sessions and hosted agents diagram](../diagrams/24-azure-dynamic-sessions-and-hosted-agents.svg)

**Think of it:** Sealed booths for code, private offices for whole agents.

**Why it helps:** VM-grade isolation with managed pools.

**Watch out:** Dynamic sessions are preview; check region and limits.

## Key facts

| Fact | Meaning |
|---|---|
| Hyper-V | per session |
| 220 s | max per execution |
| 128 MB | max upload |
| 2–240 min | hosted agent idle timeout |

## How it works

1. Create a session pool
2. Call it with a per-user identifier
3. Run code in the isolated session
4. Idle sessions are destroyed

## Code: `azure_session.sh`

```bash
# Upload a file into a user's session, then run code on it
POOL="https://<REGION>.dynamicsessions.io/subscriptions/<SUB>/resourceGroups/<RG>/sessionPools/<POOL>"
TOKEN=$(az account get-access-token --resource https://dynamicsessions.io --query accessToken -o tsv)

curl -X POST "$POOL/files/upload?api-version=2025-10-02-preview&identifier=user-42" \
  -H "Authorization: Bearer $TOKEN" -F "file=@sales.csv"

curl -X POST "$POOL/executions?api-version=2025-10-02-preview&identifier=user-42" \
  -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" \
  -d '{"properties":{"codeInputType":"inline","executionType":"synchronous",
       "code":"import pandas as pd; print(pd.read_csv(\"/mnt/data/sales.csv\").shape)"}}'
```

File: [`code/24-azure-dynamic-sessions-and-hosted-agents/azure_session.sh`](../code/24-azure-dynamic-sessions-and-hosted-agents/azure_session.sh)

## Expert tips

- Use managed identity for pool access.
- Turn on network isolation.
- Keep identifiers per user.

## Common mistakes

- Sharing identifiers between users.
- Uploading secrets to sessions.
- Ignoring preview limitations.

## Interview question

**Code interpreter vs custom container sessions?**

Code interpreter is a managed Python sandbox; custom container runs your own image with the same isolation.

---
Source: Microsoft Learn: dynamic sessions code interpreter (REST)
