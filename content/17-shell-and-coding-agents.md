---
title: "Shell and coding agents"
part: "Part 4: What agents do inside"
order: 17
source: "Daytona docs: getting started, git and process APIs (v0 namespace)"
---

# Shell and coding agents

*Clone, install, test and commit inside a throwaway box.*

> **In simple words:** A coding agent clones a code repository into a sandbox, installs dependencies, edits files and runs tests there. It then returns the changes for a person to review.
>
> **Example:** The agent clones a project, fixes a failing test, runs the full test suite in the sandbox and opens a pull request. A developer reviews and merges it.

![Shell and coding agents diagram](../diagrams/17-shell-and-coding-agents.svg)

**Think of it:** A contractor working in a showroom copy of your house.

**Why it helps:** Real builds and tests without touching developer laptops.

**Watch out:** Repos can contain injected instructions in files and history.

## Key facts

| Fact | Meaning |
|---|---|
| Clone | into the workspace |
| Install | through allowlisted mirrors |
| Test | inside the sandbox |
| Review | humans merge |

## How it works

1. Create a sandbox from a dev image
2. Clone the repo into the workspace
3. Agent edits, installs and tests
4. Return a diff or open a PR for review

## Code: `coding_agent.py`

```python
from daytona import Daytona          # pip install "daytona[v0-sdk]"

daytona = Daytona()                  # reads DAYTONA_API_KEY
sandbox = daytona.v0.create()

sandbox.git.clone("https://github.com/octocat/Hello-World.git", "repo")
result = sandbox.process.exec("cd repo && ls -la && git log --oneline -3")
print(result.result)

sandbox.delete()
```

File: [`code/17-shell-and-coding-agents/coding_agent.py`](../code/17-shell-and-coding-agents/coding_agent.py)

## Expert tips

- Use read-only repo tokens where possible.
- Run tests offline after installing.
- Require human review before merge.

## Common mistakes

- Giving push rights to main.
- Running postinstall scripts with network on.
- Trusting instructions found in repo files.

## Interview question

**Why run coding agents remotely in sandboxes?**

Builds and tests run untrusted code; isolating them protects developer machines and secrets.

---
Source: Daytona docs: getting started, git and process APIs (v0 namespace)
