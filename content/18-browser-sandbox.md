---
title: "Browser sandbox"
part: "Part 4: What agents do inside"
order: 18
source: "AWS Bedrock AgentCore Browser; bedrock-agentcore SDK (browser_session)"
---

# Browser sandbox

*A real browser in the cloud that agents can drive.*

> **In simple words:** A browser sandbox is a web browser running inside an isolated cloud environment. The agent controls it with automation code, and a person can watch or take control.
>
> **Example:** The agent opens a supplier website, searches for an order number and reads the delivery date. The browser runs in the cloud, not on your laptop.

![Browser sandbox diagram](../diagrams/18-browser-sandbox.svg)

**Think of it:** A rented computer in a glass room, with a supervisor watching.

**Why it helps:** Agents use websites with no API, safely away from your machine.

**Watch out:** Web pages are the main prompt-injection vector.

## Key facts

| Fact | Meaning |
|---|---|
| CDP | Chrome DevTools Protocol |
| Playwright | standard automation library |
| Live view | human watch and takeover |
| Recording | replay for audit |

## How it works

1. Start a managed browser session
2. Connect Playwright over WebSocket
3. Agent navigates, reads and fills forms
4. Human can watch or take control

## Code: `browser.py`

```python
from bedrock_agentcore.tools.browser_client import browser_session
from playwright.sync_api import sync_playwright

with browser_session("us-east-1") as client:
    ws_url, headers = client.generate_ws_headers()
    with sync_playwright() as p:
        browser = p.chromium.connect_over_cdp(ws_url, headers=headers)
        page = browser.contexts[0].pages[0]
        page.goto("https://example.com")
        print(page.title())
```

File: [`code/18-browser-sandbox/browser.py`](../code/18-browser-sandbox/browser.py)

## Expert tips

- Allowlist sites per task.
- Hand logins and payments to humans.
- Prefer APIs when they exist.

## Common mistakes

- Letting the agent follow instructions on pages.
- Saving passwords in the session.
- No recording for sensitive flows.

## Interview question

**What is the biggest browser-agent risk?**

Indirect prompt injection from page content steering the agent's actions.

---
Source: AWS Bedrock AgentCore Browser; bedrock-agentcore SDK (browser_session)
