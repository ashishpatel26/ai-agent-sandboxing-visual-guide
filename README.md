<div align="center">

<a href="https://ashishpatel26.github.io/ai-agent-sandboxing-visual-guide/"><img src="images/animated/banner.svg" alt="AI Agent Sandboxes in Pictures. 29 topics, one page and one picture each, and code you can watch run." width="100%"></a>

# AI Agent Sandboxes in Pictures

**How to let agents run code, browse and act, safely**

29 topics, from containers and microVMs to secrets, egress and cloud sandboxes. One page and one moving picture each, in plain English.

[![License: CC BY 4.0](https://img.shields.io/badge/license-CC%20BY%204.0-1d4ed8)](LICENSE)
[![Topics](https://img.shields.io/badge/topics-29-6d28d9)](#all-29-topics)
[![Code listings](https://img.shields.io/badge/code%20listings-24-0f766e)](#watch-the-code-run)
[![GitHub stars](https://img.shields.io/github/stars/ashishpatel26/ai-agent-sandboxing-visual-guide?style=flat&logo=github&color=c2410c)](https://github.com/ashishpatel26/ai-agent-sandboxing-visual-guide/stargazers)
[![From the maker of 500 AI Agents Projects](https://img.shields.io/github/stars/ashishpatel26/500-AI-Agents-Projects?style=flat&label=From%20the%20maker%20of%20500%20AI%20Agents%20Projects&color=15803d)](https://github.com/ashishpatel26/500-AI-Agents-Projects)

[![Read online](https://img.shields.io/badge/Read%20online-6d28d9?style=for-the-badge)](https://ashishpatel26.github.io/ai-agent-sandboxing-visual-guide/)
[![Download PDF](https://img.shields.io/badge/Download%20PDF-be123c?style=for-the-badge)](book/AI-Agent-Sandboxes-in-Pictures-Lab-Edition.pdf)
[![Watch the code run](https://img.shields.io/badge/Watch%20the%20code%20run-0f766e?style=for-the-badge)](#watch-the-code-run)
[![Interview questions](https://img.shields.io/badge/Interview%20questions-1d4ed8?style=for-the-badge)](interview-questions.md)

</div>

## Read it like a real book

**[Open the book in your browser](https://ashishpatel26.github.io/ai-agent-sandboxing-visual-guide/)**: turn the pages, watch every diagram move, and press **Run** on a code block to see what it prints.

Prefer a file? There are two editions:

| Edition | Pages | Best for |
|---|--:|---|
| [Lab Edition](book/AI-Agent-Sandboxes-in-Pictures-Lab-Edition.pdf) | 36 | One page per topic. This is the one in the online reader. |
| [Elite Edition](book/AI-Agent-Sandboxes-in-Pictures.pdf) | 70 | A picture page and a deep dive per topic, plus design patterns, key numbers and a production checklist. |

## See it in motion

Six of the 29 diagrams. Click a card to open its topic.

<table>
  <tr>
    <td width="33%"><a href="parts/1-why-sandboxes.md#what-an-agent-sandbox-is"><img src="diagrams/01-what-an-agent-sandbox-is.svg" alt="What an agent sandbox is: a disposable computer the agent can break without hurting yours"></a></td>
    <td width="33%"><a href="parts/1-why-sandboxes.md#threat-model-and-the-lethal-trifecta"><img src="diagrams/02-threat-model-and-the-lethal-trifecta.svg" alt="The lethal trifecta: private data, untrusted content and a way out"></a></td>
    <td width="33%"><a href="parts/2-isolation-technology.md#firecracker-microvms"><img src="diagrams/07-firecracker-microvms.svg" alt="Firecracker microVMs: tiny virtual machines, each with its own kernel"></a></td>
  </tr>
  <tr>
    <td width="33%"><a href="parts/3-building-blocks.md#default-deny-network-egress"><img src="diagrams/11-default-deny-network-egress.svg" alt="Default-deny network egress: no outbound traffic unless it is on the list"></a></td>
    <td width="33%"><a href="parts/4-what-agents-do-inside.md#parallel-forks"><img src="diagrams/21-parallel-forks.svg" alt="Parallel forks: try several approaches at once from one starting point"></a></td>
    <td width="33%"><a href="parts/6-operating-safely.md#containing-prompt-injection"><img src="diagrams/28-containing-prompt-injection.svg" alt="Containing prompt injection: assume the model is fooled and limit what it can do"></a></td>
  </tr>
</table>

## Explore the 6 parts

Each part builds on the one before.

<table>
  <tr>
    <td width="33%"><a href="parts/1-why-sandboxes.md"><img src="images/parts/1-why-sandboxes.png" alt="Part 1: Why sandboxes, 4 topics"></a></td>
    <td width="33%"><a href="parts/2-isolation-technology.md"><img src="images/parts/2-isolation-technology.png" alt="Part 2: Isolation technology, 5 topics"></a></td>
    <td width="33%"><a href="parts/3-building-blocks.md"><img src="images/parts/3-building-blocks.png" alt="Part 3: Building blocks, 6 topics"></a></td>
  </tr>
  <tr>
    <td width="33%"><a href="parts/4-what-agents-do-inside.md"><img src="images/parts/4-what-agents-do-inside.png" alt="Part 4: What agents do inside, 6 topics"></a></td>
    <td width="33%"><a href="parts/5-platforms.md"><img src="images/parts/5-platforms.png" alt="Part 5: Platforms, 6 topics"></a></td>
    <td width="33%"><a href="parts/6-operating-safely.md"><img src="images/parts/6-operating-safely.png" alt="Part 6: Operating safely, 2 topics"></a></td>
  </tr>
</table>

## Where to start

| You are | Read these first |
|---|---|
| **New to sandboxes** | [What an agent sandbox is](parts/1-why-sandboxes.md#what-an-agent-sandbox-is) → [Threat model](parts/1-why-sandboxes.md#threat-model-and-the-lethal-trifecta) → [The isolation ladder](parts/1-why-sandboxes.md#the-isolation-ladder) |
| **Choosing a platform** | [Choosing a sandbox](parts/1-why-sandboxes.md#choosing-a-sandbox) → [E2B, Daytona and Modal](parts/5-platforms.md#e2b-daytona-and-modal) → [AWS](parts/5-platforms.md#aws-agentcore-sandboxes) → [Google](parts/5-platforms.md#google-agent-sandbox) → [Azure](parts/5-platforms.md#azure-dynamic-sessions-and-hosted-agents) |
| **Building a coding agent** | [Code interpreter](parts/4-what-agents-do-inside.md#code-interpreter) → [Shell and coding agents](parts/4-what-agents-do-inside.md#shell-and-coding-agents) → [Session lifecycle](parts/3-building-blocks.md#session-lifecycle) → [Parallel forks](parts/4-what-agents-do-inside.md#parallel-forks) |
| **Securing an agent** | [Default-deny egress](parts/3-building-blocks.md#default-deny-network-egress) → [Secrets without exposure](parts/3-building-blocks.md#secrets-without-exposure) → [Containing prompt injection](parts/6-operating-safely.md#containing-prompt-injection) → [Audit and cost](parts/6-operating-safely.md#audit-observability-and-cost) |
| **Running it yourself** | [gVisor](parts/2-isolation-technology.md#gvisor) → [Kata Containers](parts/2-isolation-technology.md#kata-containers) → [Warm pools](parts/3-building-blocks.md#snapshots-and-warm-pools) → [Self-hosted on Kubernetes](parts/5-platforms.md#self-hosted-on-kubernetes) |
| **Preparing for an interview** | [29 questions with short answers](interview-questions.md) |

## All 29 topics

Open a part to see its topics.

<!-- topics:start -->

<details>
<summary><b>Part 1: Why sandboxes</b> · 4 topics · What a sandbox is, what it protects you from, and how to pick one.</summary>

[Read Part 1 →](parts/1-why-sandboxes.md)

| # | Topic | In one line |
|--:|---|---|
| 1 | [What an agent sandbox is](parts/1-why-sandboxes.md#what-an-agent-sandbox-is) | A disposable computer the agent can break without hurting yours. |
| 2 | [Threat model and the lethal trifecta](parts/1-why-sandboxes.md#threat-model-and-the-lethal-trifecta) | Private data + untrusted content + a way out = data theft. |
| 3 | [The isolation ladder](parts/1-why-sandboxes.md#the-isolation-ladder) | Each step up adds a stronger wall between agent and host. |
| 4 | [Choosing a sandbox](parts/1-why-sandboxes.md#choosing-a-sandbox) | Five questions decide almost every choice. |

</details>

<details>
<summary><b>Part 2: Isolation technology</b> · 5 topics · The walls: containers, gVisor, microVMs and full VMs.</summary>

[Read Part 2 →](parts/2-isolation-technology.md)

| # | Topic | In one line |
|--:|---|---|
| 5 | [Namespaces, cgroups and seccomp](parts/2-isolation-technology.md#namespaces-cgroups-and-seccomp) | The Linux building blocks under every container. |
| 6 | [gVisor](parts/2-isolation-technology.md#gvisor) | A user-space kernel that answers system calls itself. |
| 7 | [Firecracker microVMs](parts/2-isolation-technology.md#firecracker-microvms) | Tiny virtual machines that boot in about 125 ms. |
| 8 | [Kata Containers](parts/2-isolation-technology.md#kata-containers) | Each pod runs inside its own lightweight VM. |
| 9 | [Hyper-V session sandboxes](parts/2-isolation-technology.md#hyper-v-session-sandboxes) | Azure runs every session in its own Hyper-V boundary. |

</details>

<details>
<summary><b>Part 3: Building blocks</b> · 6 topics · Files, network, limits, secrets, snapshots and sessions.</summary>

[Read Part 3 →](parts/3-building-blocks.md)

| # | Topic | In one line |
|--:|---|---|
| 10 | [Workspace and filesystem rules](parts/3-building-blocks.md#workspace-and-filesystem-rules) | The agent may read and write its workspace, nothing else. |
| 11 | [Default-deny network egress](parts/3-building-blocks.md#default-deny-network-egress) | No outbound traffic unless it is on the list. |
| 12 | [Resource and time limits](parts/3-building-blocks.md#resource-and-time-limits) | Cap CPU, memory, disk and wall-clock time. |
| 13 | [Secrets without exposure](parts/3-building-blocks.md#secrets-without-exposure) | The agent uses credentials it can never read. |
| 14 | [Snapshots and warm pools](parts/3-building-blocks.md#snapshots-and-warm-pools) | Skip setup time by starting from a prepared state. |
| 15 | [Session lifecycle](parts/3-building-blocks.md#session-lifecycle) | Create, pause, resume, expire — and always clean up. |

</details>

<details>
<summary><b>Part 4: What agents do inside</b> · 6 topics · Code, shells, browsers, desktops and long jobs.</summary>

[Read Part 4 →](parts/4-what-agents-do-inside.md)

| # | Topic | In one line |
|--:|---|---|
| 16 | [Code interpreter](parts/4-what-agents-do-inside.md#code-interpreter) | Stateful Python for analysis, charts and exact maths. |
| 17 | [Shell and coding agents](parts/4-what-agents-do-inside.md#shell-and-coding-agents) | Clone, install, test and commit inside a throwaway box. |
| 18 | [Browser sandbox](parts/4-what-agents-do-inside.md#browser-sandbox) | A real browser in the cloud that agents can drive. |
| 19 | [Computer use on a desktop](parts/4-what-agents-do-inside.md#computer-use-on-a-desktop) | Agents click and type on a full virtual desktop. |
| 20 | [Long-running background jobs](parts/4-what-agents-do-inside.md#long-running-background-jobs) | Hours-long work without a user watching. |
| 21 | [Parallel forks](parts/4-what-agents-do-inside.md#parallel-forks) | Try several approaches at once from one starting point. |

</details>

<details>
<summary><b>Part 5: Platforms</b> · 6 topics · AWS, Google, Azure, E2B, Daytona, Modal, Vercel and Kubernetes.</summary>

[Read Part 5 →](parts/5-platforms.md)

| # | Topic | In one line |
|--:|---|---|
| 22 | [AWS: AgentCore sandboxes](parts/5-platforms.md#aws-agentcore-sandboxes) | Managed Code Interpreter and Browser in microVMs. |
| 23 | [Google: Agent Sandbox](parts/5-platforms.md#google-agent-sandbox) | gVisor sandboxes on GKE, or managed on Agent Platform. |
| 24 | [Azure: dynamic sessions and hosted agents](parts/5-platforms.md#azure-dynamic-sessions-and-hosted-agents) | Hyper-V sessions for code; VM-isolated sandboxes for agents. |
| 25 | [E2B, Daytona and Modal](parts/5-platforms.md#e2b-daytona-and-modal) | Developer-first sandbox clouds compared. |
| 26 | [Vercel Sandbox and edge options](parts/5-platforms.md#vercel-sandbox-and-edge-options) | Firecracker microVMs from a TypeScript SDK. |
| 27 | [Self-hosted on Kubernetes](parts/5-platforms.md#self-hosted-on-kubernetes) | Run your own sandbox platform with open-source parts. |

</details>

<details>
<summary><b>Part 6: Operating safely</b> · 2 topics · Contain prompt injection, and know what every sandbox did.</summary>

[Read Part 6 →](parts/6-operating-safely.md)

| # | Topic | In one line |
|--:|---|---|
| 28 | [Containing prompt injection](parts/6-operating-safely.md#containing-prompt-injection) | Assume the model is fooled; limit what it can then do. |
| 29 | [Audit, observability and cost](parts/6-operating-safely.md#audit-observability-and-cost) | Know what every sandbox did and what it cost. |

</details>

<!-- topics:end -->

## Watch the code run

All 24 listings, part by part. Each one types itself out, then shows what it prints.

> [!NOTE]
> The output is an example of what to expect, not a recording. The listings were checked against the SDK signatures in December 2026 but were not run, because they need your own cloud accounts and API keys. Ids, versions and file contents will differ on your side.

<!-- runs:start -->

### Part 1: Why sandboxes

<table>
  <tr><th>Topic</th><th>Code and what it prints</th></tr>
  <tr>
    <td width="28%" valign="top"><b>1. <a href="parts/1-why-sandboxes.md#what-an-agent-sandbox-is">What an agent sandbox is</a></b><br><br>A disposable computer the agent can break without hurting yours.<br><br><code>python first_sandbox.py</code><br><br><a href="code/01-what-an-agent-sandbox-is/first_sandbox.py">Open first_sandbox.py</a></td>
    <td width="72%"><a href="code/01-what-an-agent-sandbox-is/first_sandbox.py"><img src="images/runs/01-what-an-agent-sandbox-is.svg" width="100%" alt="first_sandbox.py typed out line by line, followed by its example output"></a></td>
  </tr>
</table>

No code, but a checklist: [Threat model and the lethal trifecta](parts/1-why-sandboxes.md#threat-model-and-the-lethal-trifecta), [The isolation ladder](parts/1-why-sandboxes.md#the-isolation-ladder), [Choosing a sandbox](parts/1-why-sandboxes.md#choosing-a-sandbox).

### Part 2: Isolation technology

<table>
  <tr><th>Topic</th><th>Code and what it prints</th></tr>
  <tr>
    <td width="28%" valign="top"><b>5. <a href="parts/2-isolation-technology.md#namespaces-cgroups-and-seccomp">Namespaces, cgroups and seccomp</a></b><br><br>The Linux building blocks under every container.<br><br><code>kubectl apply -f hardened-pod.yaml</code><br><code>kubectl describe pod agent-job | grep -A2 Limits</code><br><br><a href="code/05-namespaces-cgroups-and-seccomp/hardened-pod.yaml">Open hardened-pod.yaml</a></td>
    <td width="72%"><a href="code/05-namespaces-cgroups-and-seccomp/hardened-pod.yaml"><img src="images/runs/05-namespaces-cgroups-and-seccomp.svg" width="100%" alt="hardened-pod.yaml typed out line by line, followed by its example output"></a></td>
  </tr>
  <tr>
    <td width="28%" valign="top"><b>6. <a href="parts/2-isolation-technology.md#gvisor">gVisor</a></b><br><br>A user-space kernel that answers system calls itself.<br><br><code>kubectl apply -f gvisor.yaml</code><br><code>kubectl logs agent-code-runner</code><br><br><a href="code/06-gvisor/gvisor.yaml">Open gvisor.yaml</a></td>
    <td width="72%"><a href="code/06-gvisor/gvisor.yaml"><img src="images/runs/06-gvisor.svg" width="100%" alt="gvisor.yaml typed out line by line, followed by its example output"></a></td>
  </tr>
  <tr>
    <td width="28%" valign="top"><b>7. <a href="parts/2-isolation-technology.md#firecracker-microvms">Firecracker microVMs</a></b><br><br>Tiny virtual machines that boot in about 125 ms.<br><br><code>bash firecracker.sh</code><br><br><a href="code/07-firecracker-microvms/firecracker.sh">Open firecracker.sh</a></td>
    <td width="72%"><a href="code/07-firecracker-microvms/firecracker.sh"><img src="images/runs/07-firecracker-microvms.svg" width="100%" alt="firecracker.sh typed out line by line, followed by its example output"></a></td>
  </tr>
  <tr>
    <td width="28%" valign="top"><b>8. <a href="parts/2-isolation-technology.md#kata-containers">Kata Containers</a></b><br><br>Each pod runs inside its own lightweight VM.<br><br><code>kubectl apply -f kata-pod.yaml</code><br><code>kubectl logs agent-in-vm</code><br><br><a href="code/08-kata-containers/kata-pod.yaml">Open kata-pod.yaml</a></td>
    <td width="72%"><a href="code/08-kata-containers/kata-pod.yaml"><img src="images/runs/08-kata-containers.svg" width="100%" alt="kata-pod.yaml typed out line by line, followed by its example output"></a></td>
  </tr>
  <tr>
    <td width="28%" valign="top"><b>9. <a href="parts/2-isolation-technology.md#hyper-v-session-sandboxes">Hyper-V session sandboxes</a></b><br><br>Azure runs every session in its own Hyper-V boundary.<br><br><code>bash execute.sh</code><br><br><a href="code/09-hyper-v-session-sandboxes/execute.sh">Open execute.sh</a></td>
    <td width="72%"><a href="code/09-hyper-v-session-sandboxes/execute.sh"><img src="images/runs/09-hyper-v-session-sandboxes.svg" width="100%" alt="execute.sh typed out line by line, followed by its example output"></a></td>
  </tr>
</table>

### Part 3: Building blocks

<table>
  <tr><th>Topic</th><th>Code and what it prints</th></tr>
  <tr>
    <td width="28%" valign="top"><b>10. <a href="parts/3-building-blocks.md#workspace-and-filesystem-rules">Workspace and filesystem rules</a></b><br><br>The agent may read and write its workspace, nothing else.<br><br><code>python workspace.py</code><br><br><a href="code/10-workspace-and-filesystem-rules/workspace.py">Open workspace.py</a></td>
    <td width="72%"><a href="code/10-workspace-and-filesystem-rules/workspace.py"><img src="images/runs/10-workspace-and-filesystem-rules.svg" width="100%" alt="workspace.py typed out line by line, followed by its example output"></a></td>
  </tr>
  <tr>
    <td width="28%" valign="top"><b>11. <a href="parts/3-building-blocks.md#default-deny-network-egress">Default-deny network egress</a></b><br><br>No outbound traffic unless it is on the list.<br><br><code>python egress.py</code><br><br><a href="code/11-default-deny-network-egress/egress.py">Open egress.py</a></td>
    <td width="72%"><a href="code/11-default-deny-network-egress/egress.py"><img src="images/runs/11-default-deny-network-egress.svg" width="100%" alt="egress.py typed out line by line, followed by its example output"></a></td>
  </tr>
  <tr>
    <td width="28%" valign="top"><b>12. <a href="parts/3-building-blocks.md#resource-and-time-limits">Resource and time limits</a></b><br><br>Cap CPU, memory, disk and wall-clock time.<br><br><code>python limits.py</code><br><br><a href="code/12-resource-and-time-limits/limits.py">Open limits.py</a></td>
    <td width="72%"><a href="code/12-resource-and-time-limits/limits.py"><img src="images/runs/12-resource-and-time-limits.svg" width="100%" alt="limits.py typed out line by line, followed by its example output"></a></td>
  </tr>
  <tr>
    <td width="28%" valign="top"><b>13. <a href="parts/3-building-blocks.md#secrets-without-exposure">Secrets without exposure</a></b><br><br>The agent uses credentials it can never read.<br><br><code>python secrets_outside.py</code><br><br><a href="code/13-secrets-without-exposure/secrets_outside.py">Open secrets_outside.py</a></td>
    <td width="72%"><a href="code/13-secrets-without-exposure/secrets_outside.py"><img src="images/runs/13-secrets-without-exposure.svg" width="100%" alt="secrets_outside.py typed out line by line, followed by its example output"></a></td>
  </tr>
  <tr>
    <td width="28%" valign="top"><b>14. <a href="parts/3-building-blocks.md#snapshots-and-warm-pools">Snapshots and warm pools</a></b><br><br>Skip setup time by starting from a prepared state.<br><br><code>kubectl apply -f warmpool.yaml</code><br><br><a href="code/14-snapshots-and-warm-pools/warmpool.yaml">Open warmpool.yaml</a></td>
    <td width="72%"><a href="code/14-snapshots-and-warm-pools/warmpool.yaml"><img src="images/runs/14-snapshots-and-warm-pools.svg" width="100%" alt="warmpool.yaml typed out line by line, followed by its example output"></a></td>
  </tr>
  <tr>
    <td width="28%" valign="top"><b>15. <a href="parts/3-building-blocks.md#session-lifecycle">Session lifecycle</a></b><br><br>Create, pause, resume, expire — and always clean up.<br><br><code>python lifecycle.py</code><br><br><a href="code/15-session-lifecycle/lifecycle.py">Open lifecycle.py</a></td>
    <td width="72%"><a href="code/15-session-lifecycle/lifecycle.py"><img src="images/runs/15-session-lifecycle.svg" width="100%" alt="lifecycle.py typed out line by line, followed by its example output"></a></td>
  </tr>
</table>

### Part 4: What agents do inside

<table>
  <tr><th>Topic</th><th>Code and what it prints</th></tr>
  <tr>
    <td width="28%" valign="top"><b>16. <a href="parts/4-what-agents-do-inside.md#code-interpreter">Code interpreter</a></b><br><br>Stateful Python for analysis, charts and exact maths.<br><br><code>python interpreter.py</code><br><br><a href="code/16-code-interpreter/interpreter.py">Open interpreter.py</a></td>
    <td width="72%"><a href="code/16-code-interpreter/interpreter.py"><img src="images/runs/16-code-interpreter.svg" width="100%" alt="interpreter.py typed out line by line, followed by its example output"></a></td>
  </tr>
  <tr>
    <td width="28%" valign="top"><b>17. <a href="parts/4-what-agents-do-inside.md#shell-and-coding-agents">Shell and coding agents</a></b><br><br>Clone, install, test and commit inside a throwaway box.<br><br><code>python coding_agent.py</code><br><br><a href="code/17-shell-and-coding-agents/coding_agent.py">Open coding_agent.py</a></td>
    <td width="72%"><a href="code/17-shell-and-coding-agents/coding_agent.py"><img src="images/runs/17-shell-and-coding-agents.svg" width="100%" alt="coding_agent.py typed out line by line, followed by its example output"></a></td>
  </tr>
  <tr>
    <td width="28%" valign="top"><b>18. <a href="parts/4-what-agents-do-inside.md#browser-sandbox">Browser sandbox</a></b><br><br>A real browser in the cloud that agents can drive.<br><br><code>python browser.py</code><br><br><a href="code/18-browser-sandbox/browser.py">Open browser.py</a></td>
    <td width="72%"><a href="code/18-browser-sandbox/browser.py"><img src="images/runs/18-browser-sandbox.svg" width="100%" alt="browser.py typed out line by line, followed by its example output"></a></td>
  </tr>
  <tr>
    <td width="28%" valign="top"><b>20. <a href="parts/4-what-agents-do-inside.md#long-running-background-jobs">Long-running background jobs</a></b><br><br>Hours-long work without a user watching.<br><br><code>python long_job.py</code><br><br><a href="code/20-long-running-background-jobs/long_job.py">Open long_job.py</a></td>
    <td width="72%"><a href="code/20-long-running-background-jobs/long_job.py"><img src="images/runs/20-long-running-background-jobs.svg" width="100%" alt="long_job.py typed out line by line, followed by its example output"></a></td>
  </tr>
  <tr>
    <td width="28%" valign="top"><b>21. <a href="parts/4-what-agents-do-inside.md#parallel-forks">Parallel forks</a></b><br><br>Try several approaches at once from one starting point.<br><br><code>python forks.py</code><br><br><a href="code/21-parallel-forks/forks.py">Open forks.py</a></td>
    <td width="72%"><a href="code/21-parallel-forks/forks.py"><img src="images/runs/21-parallel-forks.svg" width="100%" alt="forks.py typed out line by line, followed by its example output"></a></td>
  </tr>
</table>

No code, but a checklist: [Computer use on a desktop](parts/4-what-agents-do-inside.md#computer-use-on-a-desktop).

### Part 5: Platforms

<table>
  <tr><th>Topic</th><th>Code and what it prints</th></tr>
  <tr>
    <td width="28%" valign="top"><b>22. <a href="parts/5-platforms.md#aws-agentcore-sandboxes">AWS: AgentCore sandboxes</a></b><br><br>Managed Code Interpreter and Browser in microVMs.<br><br><code>python agentcore_code.py</code><br><br><a href="code/22-aws-agentcore-sandboxes/agentcore_code.py">Open agentcore_code.py</a></td>
    <td width="72%"><a href="code/22-aws-agentcore-sandboxes/agentcore_code.py"><img src="images/runs/22-aws-agentcore-sandboxes.svg" width="100%" alt="agentcore_code.py typed out line by line, followed by its example output"></a></td>
  </tr>
  <tr>
    <td width="28%" valign="top"><b>23. <a href="parts/5-platforms.md#google-agent-sandbox">Google: Agent Sandbox</a></b><br><br>gVisor sandboxes on GKE, or managed on Agent Platform.<br><br><code>python gke_sandbox.py</code><br><br><a href="code/23-google-agent-sandbox/gke_sandbox.py">Open gke_sandbox.py</a></td>
    <td width="72%"><a href="code/23-google-agent-sandbox/gke_sandbox.py"><img src="images/runs/23-google-agent-sandbox.svg" width="100%" alt="gke_sandbox.py typed out line by line, followed by its example output"></a></td>
  </tr>
  <tr>
    <td width="28%" valign="top"><b>24. <a href="parts/5-platforms.md#azure-dynamic-sessions-and-hosted-agents">Azure: dynamic sessions and hosted agents</a></b><br><br>Hyper-V sessions for code; VM-isolated sandboxes for agents.<br><br><code>bash azure_session.sh</code><br><br><a href="code/24-azure-dynamic-sessions-and-hosted-agents/azure_session.sh">Open azure_session.sh</a></td>
    <td width="72%"><a href="code/24-azure-dynamic-sessions-and-hosted-agents/azure_session.sh"><img src="images/runs/24-azure-dynamic-sessions-and-hosted-agents.svg" width="100%" alt="azure_session.sh typed out line by line, followed by its example output"></a></td>
  </tr>
  <tr>
    <td width="28%" valign="top"><b>25. <a href="parts/5-platforms.md#e2b-daytona-and-modal">E2B, Daytona and Modal</a></b><br><br>Developer-first sandbox clouds compared.<br><br><code>python three_providers.py</code><br><br><a href="code/25-e2b-daytona-and-modal/three_providers.py">Open three_providers.py</a></td>
    <td width="72%"><a href="code/25-e2b-daytona-and-modal/three_providers.py"><img src="images/runs/25-e2b-daytona-and-modal.svg" width="100%" alt="three_providers.py typed out line by line, followed by its example output"></a></td>
  </tr>
  <tr>
    <td width="28%" valign="top"><b>26. <a href="parts/5-platforms.md#vercel-sandbox-and-edge-options">Vercel Sandbox and edge options</a></b><br><br>Firecracker microVMs from a TypeScript SDK.<br><br><code>npx tsx sandbox.ts</code><br><br><a href="code/26-vercel-sandbox-and-edge-options/sandbox.ts">Open sandbox.ts</a></td>
    <td width="72%"><a href="code/26-vercel-sandbox-and-edge-options/sandbox.ts"><img src="images/runs/26-vercel-sandbox-and-edge-options.svg" width="100%" alt="sandbox.ts typed out line by line, followed by its example output"></a></td>
  </tr>
  <tr>
    <td width="28%" valign="top"><b>27. <a href="parts/5-platforms.md#self-hosted-on-kubernetes">Self-hosted on Kubernetes</a></b><br><br>Run your own sandbox platform with open-source parts.<br><br><code>kubectl apply -f deny-egress.yaml</code><br><br><a href="code/27-self-hosted-on-kubernetes/deny-egress.yaml">Open deny-egress.yaml</a></td>
    <td width="72%"><a href="code/27-self-hosted-on-kubernetes/deny-egress.yaml"><img src="images/runs/27-self-hosted-on-kubernetes.svg" width="100%" alt="deny-egress.yaml typed out line by line, followed by its example output"></a></td>
  </tr>
</table>

### Part 6: Operating safely

<table>
  <tr><th>Topic</th><th>Code and what it prints</th></tr>
  <tr>
    <td width="28%" valign="top"><b>29. <a href="parts/6-operating-safely.md#audit-observability-and-cost">Audit, observability and cost</a></b><br><br>Know what every sandbox did and what it cost.<br><br><code>python metadata.py</code><br><br><a href="code/29-audit-observability-and-cost/metadata.py">Open metadata.py</a></td>
    <td width="72%"><a href="code/29-audit-observability-and-cost/metadata.py"><img src="images/runs/29-audit-observability-and-cost.svg" width="100%" alt="metadata.py typed out line by line, followed by its example output"></a></td>
  </tr>
</table>

No code, but a checklist: [Containing prompt injection](parts/6-operating-safely.md#containing-prompt-injection).

<!-- runs:end -->

### Run one yourself

```bash
git clone https://github.com/ashishpatel26/ai-agent-sandboxing-visual-guide.git
cd ai-agent-sandboxing-visual-guide
pip install -r code/requirements.txt
export E2B_API_KEY=your-key
python code/01-what-an-agent-sandbox-is/first_sandbox.py
```

The code uses official SDKs and APIs only: `e2b`, `e2b-code-interpreter`, `daytona` (v0 namespace), `modal`, `bedrock-agentcore`, `k8s-agent-sandbox`, `@vercel/sandbox`, the Azure dynamic sessions API, the Firecracker API and standard Kubernetes YAML. SDKs change, so check the provider's docs before production use.

## How to read a page

Every topic has the same parts:

| Part | What it gives you |
|---|---|
| **One line** | What the idea is |
| **In simple words** | The idea explained, with an example |
| **Diagram** | How it works, as a moving picture |
| **Think of it** | An everyday comparison to remember it by |
| **Why it helps** | What you gain by using it |
| **Watch out** | The mistake or cost to check first |
| **Code or checklist** | A short listing with its output, or a list to work through |

## What is in this repository

| Folder | What it holds |
|---|---|
| [`parts/`](parts) | One page per part, with moving diagrams and code |
| [`content/`](content) | One deep dive per topic: key facts, steps, tips and mistakes |
| [`code/`](code) | Every listing as a file |
| [`diagrams/`](diagrams) | All 29 animated diagrams, with the still originals in `diagrams/still/` |
| [`book/`](book) | Both PDF editions |
| [`scripts/`](scripts) | Builds the motion graphics, pages and website data |

## Contributing

Found a mistake, or want a topic added? [Open an issue](https://github.com/ashishpatel26/ai-agent-sandboxing-visual-guide/issues/new/choose) or read the [contributing guide](CONTRIBUTING.md).

If the guide helped you, a star helps other people find it.

## Author

Made by **Ashish Patel** ([@ashishpatel26](https://github.com/ashishpatel26)), who also made the [Agentic AI Visual Guide](https://github.com/ashishpatel26/agentic-ai-visual-guide) and maintains [500 AI Agents Projects](https://github.com/ashishpatel26/500-AI-Agents-Projects).

## License

[CC BY 4.0](LICENSE). You may share and adapt this guide, including commercially, as long as you give credit:

> "AI Agent Sandboxes in Pictures" by Ashish Patel, https://github.com/ashishpatel26/ai-agent-sandboxing-visual-guide, CC BY 4.0

The Inter font in `scripts/fonts/` is under the [SIL Open Font License](scripts/fonts/OFL.txt). To cite the guide in a paper, use the **Cite this repository** button on GitHub.
