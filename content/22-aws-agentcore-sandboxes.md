---
title: "AWS: AgentCore sandboxes"
part: "Part 5: Platforms"
order: 22
source: "AWS Bedrock AgentCore Code Interpreter docs; bedrock-agentcore SDK"
---

# AWS: AgentCore sandboxes

*Managed Code Interpreter and Browser in microVMs.*

> **In simple words:** AWS AgentCore provides managed sandboxes: a Code Interpreter for running code and a Browser for using websites. AWS runs the infrastructure, and you choose the network mode.
>
> **Example:** Your agent uploads sales.csv to an AgentCore Code Interpreter session and runs pandas code there. The session ends automatically after the timeout.

![AWS: AgentCore sandboxes diagram](../diagrams/22-aws-agentcore-sandboxes.svg)

**Think of it:** AWS-run lab benches for your agents.

**Why it helps:** No sandbox infrastructure to run; IAM and VPC built in.

**Watch out:** Pick the network mode deliberately; sandbox mode is the safest.

## Key facts

| Fact | Meaning |
|---|---|
| 15 min | default session |
| 8 h | maximum session |
| 5 GB | file input via S3 |
| VPC | private network option |

## How it works

1. Start a code or browser session
2. Upload files or connect Playwright
3. Run code or drive pages
4. Session stops; telemetry in CloudWatch

## Code: `agentcore_code.py`

```python
from bedrock_agentcore.tools.code_interpreter_client import code_session

with code_session("us-east-1") as ci:
    ci.upload_file("sales.csv", open("sales.csv").read())
    result = ci.execute_code(
        "import pandas as pd\n"
        "print(pd.read_csv('sales.csv').describe())")
    print(result)
```

File: [`code/22-aws-agentcore-sandboxes/agentcore_code.py`](../code/22-aws-agentcore-sandboxes/agentcore_code.py)

## Expert tips

- Use context managers so sessions close.
- Use custom interpreters for network rules.
- Record browser sessions to S3 for audit.

## Common mistakes

- Public network mode by default.
- Open sessions left to time out.
- No recording on sensitive browsing.

## Interview question

**Which network mode is safest?**

Sandbox mode, which has no external network access; open public or VPC access only when needed.

---
Source: AWS Bedrock AgentCore Code Interpreter docs; bedrock-agentcore SDK
