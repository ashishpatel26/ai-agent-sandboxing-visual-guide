---
title: "Parallel forks"
part: "Part 4: What agents do inside"
order: 21
source: "e2b Python SDK 2.x (Sandbox.fork)"
---

# Parallel forks

*Try several approaches at once from one starting point.*

> **In simple words:** Forking copies a prepared sandbox into several identical sandboxes. Each copy tries a different approach at the same time, and tests decide which result is best.
>
> **Example:** Three forks each try a different fix for a bug. The fork whose code passes all tests is kept; the other two are deleted.

![Parallel forks diagram](../diagrams/21-parallel-forks.svg)

**Think of it:** Three chefs cook the same dish three ways; you taste and pick.

**Why it helps:** Better results for hard tasks in the same wall-clock time.

**Watch out:** Cost multiplies with forks; cap the count.

## Key facts

| Fact | Meaning |
|---|---|
| Fork | copy a live sandbox |
| Snapshot | or boot many from one |
| Score | tests or evaluators |
| Cap | limit forks per task |

## How it works

1. Prepare one sandbox with repo and deps
2. Fork it into N copies
3. Each fork tries a different plan
4. Score results; keep the best, kill the rest

## Code: `forks.py`

```python
from e2b import Sandbox

base = Sandbox.create()
base.commands.run("git clone https://github.com/octocat/Hello-World.git /home/user/repo")

forks = [f for f in base.fork(count=3) if not isinstance(f, Exception)]
for i, sbx in enumerate(forks):   # copies of the prepared state
    out = sbx.commands.run(f"cd /home/user/repo && echo plan-{i} && ls")
    print(i, out.exit_code)

for sbx in forks + [base]:
    sbx.kill()
```

File: [`code/21-parallel-forks/forks.py`](../code/21-parallel-forks/forks.py)

## Expert tips

- Use automated tests as the judge.
- Kill losers immediately.
- Log which plan won for learning.

## Common mistakes

- Unlimited forks.
- No objective way to compare results.
- Forgetting to clean up losing forks.

## Interview question

**Why fork instead of retrying sequentially?**

Parallel attempts explore more options in the same time, and tests pick the winner.

---
Source: e2b Python SDK 2.x (Sandbox.fork)
