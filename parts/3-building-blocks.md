# Part 3: Building blocks

Files, network, limits, secrets, snapshots and sessions.

<img src="../images/parts/3-building-blocks.png" width="100%" alt="">

[← Part 2: Isolation technology](2-isolation-technology.md) · [Home](../README.md) · [Part 4: What agents do inside →](4-what-agents-do-inside.md)

- [Workspace and filesystem rules](#workspace-and-filesystem-rules)
- [Default-deny network egress](#default-deny-network-egress)
- [Resource and time limits](#resource-and-time-limits)
- [Secrets without exposure](#secrets-without-exposure)
- [Snapshots and warm pools](#snapshots-and-warm-pools)
- [Session lifecycle](#session-lifecycle)

---

## Workspace and filesystem rules

The agent may read and write its workspace, nothing else.

<img src="../diagrams/10-workspace-and-filesystem-rules.svg" width="720" alt="Workspace and filesystem rules: The agent may read and write its workspace, nothing else.">

**In simple words:** The agent should only read and write files in one folder, its workspace. Files are copied in at the start and results are copied out at the end. Everything else on the system is off limits.

**Example:** You upload data.csv into /home/user/work, the agent analyses it there, and you download report.txt from the same folder. The agent cannot read anything outside that folder.

- **Think of it:** A desk with an in-tray and out-tray; the filing cabinets are locked.
- **Why it helps:** Stops persistence tricks and data theft from host files.
- **Watch out:** Config files like AGENT.md can carry injected instructions.

<img src="../images/runs/10-workspace-and-filesystem-rules.svg" width="720" alt="workspace.py running, with example output">

<details>
<summary>Copy the code: workspace.py</summary>

```python
from e2b import Sandbox

sbx = Sandbox.create()
# Copy in only what the task needs
sbx.files.write("/home/user/work/data.csv", open("data.csv").read())

sbx.commands.run("cd /home/user/work && python3 -c \"import csv; print(sum(1 for _ in open('data.csv')))\"")

# Copy results out explicitly, then destroy
report = sbx.files.read("/home/user/work/data.csv")
sbx.kill()
```

</details>

[Key facts, steps, tips and mistakes →](../content/10-workspace-and-filesystem-rules.md)

---

## Default-deny network egress

No outbound traffic unless it is on the list.

<img src="../diagrams/11-default-deny-network-egress.svg" width="720" alt="Default-deny network egress: No outbound traffic unless it is on the list.">

**In simple words:** Default-deny egress means the sandbox cannot connect to the internet unless a destination is explicitly allowed. You add only the sites the task needs.

**Example:** A sandbox may reach the Python package site to install pandas, but every other address is blocked, so stolen data cannot be uploaded anywhere.

- **Think of it:** A building with one guarded exit and a guest list.
- **Why it helps:** Stops exfiltration and reverse shells even after injection.
- **Watch out:** Allowing a whole cloud domain can still allow exfiltration.

<img src="../images/runs/11-default-deny-network-egress.svg" width="720" alt="egress.py running, with example output">

<details>
<summary>Copy the code: egress.py</summary>

```python
import modal

app = modal.App.lookup("agent-sandboxes", create_if_missing=True)

# Fully offline sandbox
offline = modal.Sandbox.create(app=app, block_network=True)

# Only selected networks reachable
limited = modal.Sandbox.create(
    app=app,
    cidr_allowlist=["151.101.0.0/16"],   # example range for a package mirror
)
print(limited.exec("python3", "-c", "print('ok')").stdout.read())
offline.terminate(); limited.terminate()
```

</details>

[Key facts, steps, tips and mistakes →](../content/11-default-deny-network-egress.md)

---

## Resource and time limits

Cap CPU, memory, disk and wall-clock time.

<img src="../diagrams/12-resource-and-time-limits.svg" width="720" alt="Resource and time limits: Cap CPU, memory, disk and wall-clock time.">

**In simple words:** Resource limits set a maximum for CPU, memory and running time. When a sandbox goes over a limit, it is slowed down or stopped.

**Example:** A sandbox gets 2 CPUs, 2 GB of memory and 10 minutes. If the agent's code gets stuck in an endless loop, it is stopped after 10 minutes.

- **Think of it:** A pre-paid meter on every room.
- **Why it helps:** Contains fork bombs, infinite loops and crypto-mining.
- **Watch out:** Too-tight limits make real tasks fail mysteriously.

<img src="../images/runs/12-resource-and-time-limits.svg" width="720" alt="limits.py running, with example output">

<details>
<summary>Copy the code: limits.py</summary>

```python
from e2b import Sandbox

sbx = Sandbox.create(
    timeout=600,        # whole sandbox lives at most 10 minutes
    cpu_count=2,
    memory_mb=2048,
)
# Per-command limit (seconds)
result = sbx.commands.run("python3 heavy_task.py", timeout=120)

sbx.set_timeout(900)    # extend if the task legitimately needs more
sbx.kill()
```

</details>

[Key facts, steps, tips and mistakes →](../content/12-resource-and-time-limits.md)

---

## Secrets without exposure

The agent uses credentials it can never read.

<img src="../diagrams/13-secrets-without-exposure.svg" width="720" alt="Secrets without exposure: The agent uses credentials it can never read.">

**In simple words:** Secrets such as API keys should not be placed inside the sandbox. Instead, a gateway outside the sandbox adds the key when the agent calls a tool. The agent uses the tool but never sees the key.

**Example:** The agent asks to create a GitHub issue. The gateway attaches a short-lived GitHub token and makes the call. If the sandbox is compromised, there is no token inside to steal.

- **Think of it:** A valet who drives the car but never gets the house keys.
- **Why it helps:** Removes the most valuable target from the sandbox.
- **Watch out:** Environment variables are readable by any code inside.

<img src="../images/runs/13-secrets-without-exposure.svg" width="720" alt="secrets_outside.py running, with example output">

<details>
<summary>Copy the code: secrets_outside.py</summary>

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

</details>

[Key facts, steps, tips and mistakes →](../content/13-secrets-without-exposure.md)

---

## Snapshots and warm pools

Skip setup time by starting from a prepared state.

<img src="../diagrams/14-snapshots-and-warm-pools.svg" width="720" alt="Snapshots and warm pools: Skip setup time by starting from a prepared state.">

**In simple words:** A snapshot saves a sandbox's prepared state so new sandboxes can start from it. A warm pool keeps a few sandboxes already running. Both remove setup time.

**Example:** Installing libraries takes 40 seconds. You do it once, take a snapshot, and keep 5 sandboxes started from it. New requests get a ready sandbox in milliseconds.

- **Think of it:** Pre-heated ovens in a busy bakery.
- **Why it helps:** Interactive agents feel instant.
- **Watch out:** Idle pool members cost money; size carefully.

<img src="../images/runs/14-snapshots-and-warm-pools.svg" width="720" alt="warmpool.yaml running, with example output">

<details>
<summary>Copy the code: warmpool.yaml</summary>

```yaml
apiVersion: extensions.agents.x-k8s.io/v1beta1
kind: SandboxTemplate
metadata:
  name: python-tmpl
spec:
  podTemplate:
    spec:
      runtimeClassName: gvisor
      containers:
      - name: main
        image: python:3.12-slim
---
apiVersion: extensions.agents.x-k8s.io/v1beta1
kind: SandboxWarmPool
metadata:
  name: python-sandbox-warmpool
spec:
  replicas: 5
  sandboxTemplateRef:
    name: python-tmpl
```

</details>

[Key facts, steps, tips and mistakes →](../content/14-snapshots-and-warm-pools.md)

---

## Session lifecycle

Create, pause, resume, expire — and always clean up.

<img src="../diagrams/15-session-lifecycle.svg" width="720" alt="Session lifecycle: Create, pause, resume, expire — and always clean up.">

**In simple words:** A sandbox goes through stages: created, running, paused, resumed and deleted. Pausing saves its files and memory so it can continue later without paying for running time.

**Example:** A user stops chatting for an hour. The sandbox is paused. When the user returns, it is resumed with the same files and variables.

- **Think of it:** A laptop you close instead of shutting down.
- **Why it helps:** Stateful agents without paying for idle time.
- **Watch out:** Paused sandboxes still hold data; set retention.

<img src="../images/runs/15-session-lifecycle.svg" width="720" alt="lifecycle.py running, with example output">

<details>
<summary>Copy the code: lifecycle.py</summary>

```python
from e2b import Sandbox

sbx = Sandbox.create(timeout=900)
sbx.commands.run("echo step-1 > /tmp/progress")
sandbox_id = sbx.sandbox_id
sbx.pause()                        # saves filesystem and memory

# ...later, maybe from another process
sbx = Sandbox.connect(sandbox_id)  # resumes the paused sandbox
print(sbx.commands.run("cat /tmp/progress").stdout)
sbx.kill()
```

</details>

[Key facts, steps, tips and mistakes →](../content/15-session-lifecycle.md)

---

[← Part 2: Isolation technology](2-isolation-technology.md) · [Home](../README.md) · [Part 4: What agents do inside →](4-what-agents-do-inside.md)
