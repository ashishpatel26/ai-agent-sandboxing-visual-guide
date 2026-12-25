---
title: "Code interpreter"
part: "Part 4: What agents do inside"
order: 16
source: "E2B Code Interpreter SDK: Sandbox.run_code"
---

# Code interpreter

*Stateful Python for analysis, charts and exact maths.*

> **In simple words:** A code interpreter is a sandbox that runs code step by step and remembers variables between steps. The agent writes code, runs it, reads the output or error, and tries again if needed.
>
> **Example:** Step 1 loads a CSV into df. Step 2 runs df['sales'].sum(). Because df is still in memory, step 2 works without reloading the file.

![Code interpreter diagram](../diagrams/16-code-interpreter.svg)

**Think of it:** A calculator that remembers every step.

**Why it helps:** Exact answers where models guess.

**Watch out:** Generated code can be correct-looking and wrong.

## Key facts

| Fact | Meaning |
|---|---|
| Stateful | variables persist between calls |
| Rich output | charts and tables |
| Self-repair | errors go back to the model |
| Isolated | runs in the sandbox |

## How it works

1. Agent writes a code cell
2. Sandbox kernel runs it and keeps state
3. Outputs and errors return
4. Agent fixes and reruns if needed

## Code: `interpreter.py`

```python
from e2b_code_interpreter import Sandbox   # pip install e2b-code-interpreter

with Sandbox.create() as sbx:
    sbx.run_code("import pandas as pd\ndf = pd.DataFrame({'x': [1, 2, 3]})")
    execution = sbx.run_code("df['x'].sum()")   # df is still defined
    print(execution.text)                          # 6
```

File: [`code/16-code-interpreter/interpreter.py`](../code/16-code-interpreter/interpreter.py)

## Expert tips

- Ask the agent to print intermediate values.
- Cap retries to stop fix loops.
- Return charts as files, not just descriptions.

## Common mistakes

- Trusting final numbers without checks.
- Unlimited retry loops.
- Giving the kernel internet when it only needs data.

## Interview question

**Why keep the kernel stateful?**

Multi-step analysis builds on earlier results without reloading data each time.

---
Source: E2B Code Interpreter SDK: Sandbox.run_code
