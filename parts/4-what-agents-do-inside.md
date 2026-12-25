# Part 4: What agents do inside

Code, shells, browsers, desktops and long jobs.

<img src="../images/parts/4-what-agents-do-inside.png" width="100%" alt="">

[← Part 3: Building blocks](3-building-blocks.md) · [Home](../README.md) · [Part 5: Platforms →](5-platforms.md)

- [Code interpreter](#code-interpreter)
- [Shell and coding agents](#shell-and-coding-agents)
- [Browser sandbox](#browser-sandbox)
- [Computer use on a desktop](#computer-use-on-a-desktop)
- [Long-running background jobs](#long-running-background-jobs)
- [Parallel forks](#parallel-forks)

---

## Code interpreter

Stateful Python for analysis, charts and exact maths.

<img src="../diagrams/16-code-interpreter.svg" width="720" alt="Code interpreter: Stateful Python for analysis, charts and exact maths.">

**In simple words:** A code interpreter is a sandbox that runs code step by step and remembers variables between steps. The agent writes code, runs it, reads the output or error, and tries again if needed.

**Example:** Step 1 loads a CSV into df. Step 2 runs df['sales'].sum(). Because df is still in memory, step 2 works without reloading the file.

- **Think of it:** A calculator that remembers every step.
- **Why it helps:** Exact answers where models guess.
- **Watch out:** Generated code can be correct-looking and wrong.

<img src="../images/runs/16-code-interpreter.svg" width="720" alt="interpreter.py running, with example output">

<details>
<summary>Copy the code: interpreter.py</summary>

```python
from e2b_code_interpreter import Sandbox   # pip install e2b-code-interpreter

with Sandbox.create() as sbx:
    sbx.run_code("import pandas as pd\ndf = pd.DataFrame({'x': [1, 2, 3]})")
    execution = sbx.run_code("df['x'].sum()")   # df is still defined
    print(execution.text)                          # 6
```

</details>

[Key facts, steps, tips and mistakes →](../content/16-code-interpreter.md)

---

## Shell and coding agents

Clone, install, test and commit inside a throwaway box.

<img src="../diagrams/17-shell-and-coding-agents.svg" width="720" alt="Shell and coding agents: Clone, install, test and commit inside a throwaway box.">

**In simple words:** A coding agent clones a code repository into a sandbox, installs dependencies, edits files and runs tests there. It then returns the changes for a person to review.

**Example:** The agent clones a project, fixes a failing test, runs the full test suite in the sandbox and opens a pull request. A developer reviews and merges it.

- **Think of it:** A contractor working in a showroom copy of your house.
- **Why it helps:** Real builds and tests without touching developer laptops.
- **Watch out:** Repos can contain injected instructions in files and history.

<img src="../images/runs/17-shell-and-coding-agents.svg" width="720" alt="coding_agent.py running, with example output">

<details>
<summary>Copy the code: coding_agent.py</summary>

```python
from daytona import Daytona          # pip install "daytona[v0-sdk]"

daytona = Daytona()                  # reads DAYTONA_API_KEY
sandbox = daytona.v0.create()

sandbox.git.clone("https://github.com/octocat/Hello-World.git", "repo")
result = sandbox.process.exec("cd repo && ls -la && git log --oneline -3")
print(result.result)

sandbox.delete()
```

</details>

[Key facts, steps, tips and mistakes →](../content/17-shell-and-coding-agents.md)

---

## Browser sandbox

A real browser in the cloud that agents can drive.

<img src="../diagrams/18-browser-sandbox.svg" width="720" alt="Browser sandbox: A real browser in the cloud that agents can drive.">

**In simple words:** A browser sandbox is a web browser running inside an isolated cloud environment. The agent controls it with automation code, and a person can watch or take control.

**Example:** The agent opens a supplier website, searches for an order number and reads the delivery date. The browser runs in the cloud, not on your laptop.

- **Think of it:** A rented computer in a glass room, with a supervisor watching.
- **Why it helps:** Agents use websites with no API, safely away from your machine.
- **Watch out:** Web pages are the main prompt-injection vector.

<img src="../images/runs/18-browser-sandbox.svg" width="720" alt="browser.py running, with example output">

<details>
<summary>Copy the code: browser.py</summary>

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

</details>

[Key facts, steps, tips and mistakes →](../content/18-browser-sandbox.md)

---

## Computer use on a desktop

Agents click and type on a full virtual desktop.

<img src="../diagrams/19-computer-use-on-a-desktop.svg" width="720" alt="Computer use on a desktop: Agents click and type on a full virtual desktop.">

**In simple words:** Computer use means the agent controls a full desktop by looking at screenshots and sending mouse clicks and key presses. It is used when there is no API or web automation option.

**Example:** The agent opens an old desktop accounting app, types an invoice number into a form and reads the result from the screen. A person approves before it clicks Submit.

- **Think of it:** Remote desktop support, but the helper is an AI.
- **Why it helps:** Automates legacy desktop apps with no API.
- **Watch out:** Slow and error-prone; keep humans close.

[Key facts, steps, tips and mistakes →](../content/19-computer-use-on-a-desktop.md)

---

## Long-running background jobs

Hours-long work without a user watching.

<img src="../diagrams/20-long-running-background-jobs.svg" width="720" alt="Long-running background jobs: Hours-long work without a user watching.">

**In simple words:** Long-running jobs can take hours. The agent should save its progress regularly so that, if something fails, it can continue from the last saved point.

**Example:** An agent processes 40 batches of data. After each batch it writes a checkpoint. If it fails at batch 27, the new run starts from batch 27.

- **Think of it:** A night-shift worker who writes notes for the morning crew.
- **Why it helps:** Agents can do real batch work: migrations, reports, crawls.
- **Watch out:** Long sessions accumulate risk and cost; checkpoint and cap.

<img src="../images/runs/20-long-running-background-jobs.svg" width="720" alt="long_job.py running, with example output">

<details>
<summary>Copy the code: long_job.py</summary>

```python
import modal

app = modal.App.lookup("agent-sandboxes", create_if_missing=True)
sb = modal.Sandbox.create(
    app=app,
    image=modal.Image.debian_slim().pip_install("pandas"),
    timeout=4 * 60 * 60,      # up to 4 hours for this job
    idle_timeout=10 * 60,     # stop if idle for 10 minutes
)
proc = sb.exec("python3", "-c", "print('processing batch 1 of 40')")
print(proc.stdout.read())
sb.terminate()
```

</details>

[Key facts, steps, tips and mistakes →](../content/20-long-running-background-jobs.md)

---

## Parallel forks

Try several approaches at once from one starting point.

<img src="../diagrams/21-parallel-forks.svg" width="720" alt="Parallel forks: Try several approaches at once from one starting point.">

**In simple words:** Forking copies a prepared sandbox into several identical sandboxes. Each copy tries a different approach at the same time, and tests decide which result is best.

**Example:** Three forks each try a different fix for a bug. The fork whose code passes all tests is kept; the other two are deleted.

- **Think of it:** Three chefs cook the same dish three ways; you taste and pick.
- **Why it helps:** Better results for hard tasks in the same wall-clock time.
- **Watch out:** Cost multiplies with forks; cap the count.

<img src="../images/runs/21-parallel-forks.svg" width="720" alt="forks.py running, with example output">

<details>
<summary>Copy the code: forks.py</summary>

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

</details>

[Key facts, steps, tips and mistakes →](../content/21-parallel-forks.md)

---

[← Part 3: Building blocks](3-building-blocks.md) · [Home](../README.md) · [Part 5: Platforms →](5-platforms.md)
