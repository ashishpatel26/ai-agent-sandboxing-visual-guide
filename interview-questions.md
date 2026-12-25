# Interview Questions

[Home](README.md)

Try to answer first, then open each one to check.

<details>
<summary><b>1. Why do agents need sandboxes?</b></summary>

They execute model-generated actions, which can be wrong or attacker-influenced; a sandbox contains the damage.

[Read the topic →](parts/1-why-sandboxes.md#what-an-agent-sandbox-is)

</details>

<details>
<summary><b>2. What is the lethal trifecta?</b></summary>

An agent with private data, untrusted content and an outbound channel can be tricked into leaking that data.

[Read the topic →](parts/1-why-sandboxes.md#threat-model-and-the-lethal-trifecta)

</details>

<details>
<summary><b>3. Container vs microVM?</b></summary>

A container shares the host kernel; a microVM runs its own kernel behind a hardware virtualisation boundary.

[Read the topic →](parts/1-why-sandboxes.md#the-isolation-ladder)

</details>

<details>
<summary><b>4. What matters more, create or resume time?</b></summary>

For stateful agents, resume time, because it is paid every time the agent comes back.

[Read the topic →](parts/1-why-sandboxes.md#choosing-a-sandbox)

</details>

<details>
<summary><b>5. Why are containers not enough for untrusted code?</b></summary>

They share the host kernel; a kernel exploit escapes every namespace and cgroup at once.

[Read the topic →](parts/2-isolation-technology.md#namespaces-cgroups-and-seccomp)

</details>

<details>
<summary><b>6. How does gVisor isolate?</b></summary>

Its Sentry kernel handles the app's system calls in user space, exposing only a small set of host syscalls.

[Read the topic →](parts/2-isolation-technology.md#gvisor)

</details>

<details>
<summary><b>7. Why are microVMs popular for agents?</b></summary>

They give each sandbox its own kernel behind hardware virtualisation, yet start in well under a second.

[Read the topic →](parts/2-isolation-technology.md#firecracker-microvms)

</details>

<details>
<summary><b>8. Kata vs gVisor?</b></summary>

Kata gives each pod a real guest kernel in a VM; gVisor re-implements the kernel in user space without a VM.

[Read the topic →](parts/2-isolation-technology.md#kata-containers)

</details>

<details>
<summary><b>9. What does the session identifier do?</b></summary>

It routes calls to the same isolated session, so one user's state persists without seeing others'.

[Read the topic →](parts/2-isolation-technology.md#hyper-v-session-sandboxes)

</details>

<details>
<summary><b>10. Why block reads outside the workspace?</b></summary>

Reads of keys, tokens and other projects are how injected instructions steal data.

[Read the topic →](parts/3-building-blocks.md#workspace-and-filesystem-rules)

</details>

<details>
<summary><b>11. Why default-deny egress?</b></summary>

Even a fooled agent cannot send data out or open a remote shell if the network will not let it.

[Read the topic →](parts/3-building-blocks.md#default-deny-network-egress)

</details>

<details>
<summary><b>12. Why both sandbox and command timeouts?</b></summary>

The sandbox timeout bounds total cost; command timeouts stop one hung step without losing the session.

[Read the topic →](parts/3-building-blocks.md#resource-and-time-limits)

</details>

<details>
<summary><b>13. Why not pass API keys as environment variables?</b></summary>

Any code in the sandbox, including injected code, can read and send them.

[Read the topic →](parts/3-building-blocks.md#secrets-without-exposure)

</details>

<details>
<summary><b>14. How big should a warm pool be?</b></summary>

At least creation rate times start latency (Little's Law), plus headroom for bursts.

[Read the topic →](parts/3-building-blocks.md#snapshots-and-warm-pools)

</details>

<details>
<summary><b>15. Pause vs snapshot?</b></summary>

Pause saves one sandbox to resume later; a snapshot is a template many new sandboxes can start from.

[Read the topic →](parts/3-building-blocks.md#session-lifecycle)

</details>

<details>
<summary><b>16. Why keep the kernel stateful?</b></summary>

Multi-step analysis builds on earlier results without reloading data each time.

[Read the topic →](parts/4-what-agents-do-inside.md#code-interpreter)

</details>

<details>
<summary><b>17. Why run coding agents remotely in sandboxes?</b></summary>

Builds and tests run untrusted code; isolating them protects developer machines and secrets.

[Read the topic →](parts/4-what-agents-do-inside.md#shell-and-coding-agents)

</details>

<details>
<summary><b>18. What is the biggest browser-agent risk?</b></summary>

Indirect prompt injection from page content steering the agent's actions.

[Read the topic →](parts/4-what-agents-do-inside.md#browser-sandbox)

</details>

<details>
<summary><b>19. When is computer use the right choice?</b></summary>

Only when no API or browser automation works, and with human approval for consequential steps.

[Read the topic →](parts/4-what-agents-do-inside.md#computer-use-on-a-desktop)

</details>

<details>
<summary><b>20. How do you make long agent jobs reliable?</b></summary>

Checkpoint to durable storage, keep steps idempotent, and restart from the last checkpoint on failure.

[Read the topic →](parts/4-what-agents-do-inside.md#long-running-background-jobs)

</details>

<details>
<summary><b>21. Why fork instead of retrying sequentially?</b></summary>

Parallel attempts explore more options in the same time, and tests pick the winner.

[Read the topic →](parts/4-what-agents-do-inside.md#parallel-forks)

</details>

<details>
<summary><b>22. Which network mode is safest?</b></summary>

Sandbox mode, which has no external network access; open public or VPC access only when needed.

[Read the topic →](parts/5-platforms.md#aws-agentcore-sandboxes)

</details>

<details>
<summary><b>23. What does a SandboxClaim do?</b></summary>

It requests a sandbox from a template, ideally satisfied instantly by a pre-warmed pod.

[Read the topic →](parts/5-platforms.md#google-agent-sandbox)

</details>

<details>
<summary><b>24. Code interpreter vs custom container sessions?</b></summary>

Code interpreter is a managed Python sandbox; custom container runs your own image with the same isolation.

[Read the topic →](parts/5-platforms.md#azure-dynamic-sessions-and-hosted-agents)

</details>

<details>
<summary><b>25. How do you avoid sandbox lock-in?</b></summary>

Wrap create, run, files and destroy behind your own interface so switching providers touches one module.

[Read the topic →](parts/5-platforms.md#e2b-daytona-and-modal)

</details>

<details>
<summary><b>26. Why might a web team pick Vercel Sandbox?</b></summary>

It is a TypeScript-native microVM sandbox close to their existing web deployment workflow.

[Read the topic →](parts/5-platforms.md#vercel-sandbox-and-edge-options)

</details>

<details>
<summary><b>27. What do you need to self-host agent sandboxes?</b></summary>

An orchestrator (Agent Sandbox), a strong runtime (gVisor/Kata), network policy, and monitoring.

[Read the topic →](parts/5-platforms.md#self-hosted-on-kubernetes)

</details>

<details>
<summary><b>28. Where should injection defences live?</b></summary>

Outside the model: isolation, network policy, secret handling and approvals that hold even if the model obeys an attacker.

[Read the topic →](parts/6-operating-safely.md#containing-prompt-injection)

</details>

<details>
<summary><b>29. What should you log for each sandbox?</b></summary>

Who started it, for which task, commands run, network attempts, resource use, duration and cost.

[Read the topic →](parts/6-operating-safely.md#audit-observability-and-cost)

</details>
