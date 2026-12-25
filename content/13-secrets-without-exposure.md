---
title: "Secrets without exposure"
part: "Part 3: Building blocks"
order: 13
source: "AWS Bedrock AgentCore Identity; bedrock-agentcore Python SDK"
---

# Secrets without exposure

*The agent uses credentials it can never read.*

> **In simple words:** Secrets such as API keys should not be placed inside the sandbox. Instead, a gateway outside the sandbox adds the key when the agent calls a tool. The agent uses the tool but never sees the key.
>
> **Example:** The agent asks to create a GitHub issue. The gateway attaches a short-lived GitHub token and makes the call. If the sandbox is compromised, there is no token inside to steal.

![Secrets without exposure diagram](../diagrams/13-secrets-without-exposure.svg)

**Think of it:** A valet who drives the car but never gets the house keys.

**Why it helps:** Removes the most valuable target from the sandbox.

**Watch out:** Environment variables are readable by any code inside.

## Key facts

| Fact | Meaning |
|---|---|
| Outside | keep secrets out of the box |
| Inject | at a proxy or gateway |
| Scope | least privilege |
| Expire | minutes, not months |

## How it works

1. Store secrets in a secrets manager
2. Agent calls tools through a gateway
3. Gateway attaches a short-lived token
4. Token never enters the sandbox

## Code: `secrets_outside.py`

```python
from bedrock_agentcore.identity.auth import requires_access_token

# The token is fetched from the AgentCore token vault at call time,
# in your tool code, never placed inside the code sandbox.
@requires_access_token(
    provider_name="github-provider",
    scopes=["repo"],
    auth_flow="M2M",
)
async def open_issue(title: str, *, access_token: str):
    ...  # call the GitHub API with access_token
```

File: [`code/13-secrets-without-exposure/secrets_outside.py`](../code/13-secrets-without-exposure/secrets_outside.py)

## Expert tips

- Prefer per-user OAuth tokens over shared keys.
- Rotate automatically.
- Alert on unusual token use.

## Common mistakes

- API keys in environment variables of the sandbox.
- Long-lived admin tokens.
- Keys written into generated code.

## Interview question

**Why not pass API keys as environment variables?**

Any code in the sandbox, including injected code, can read and send them.

---
Source: AWS Bedrock AgentCore Identity; bedrock-agentcore Python SDK
