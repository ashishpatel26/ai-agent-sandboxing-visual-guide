---
title: "Google: Agent Sandbox"
part: "Part 5: Platforms"
order: 23
source: "agent-sandbox.sigs.k8s.io: Python client; GKE Agent Sandbox docs"
---

# Google: Agent Sandbox

*gVisor sandboxes on GKE, or managed on Agent Platform.*

> **In simple words:** Google's Agent Sandbox adds new Kubernetes resources for creating sandboxes. A warm pool keeps sandboxes ready, and gVisor or Kata provides the isolation.
>
> **Example:** Your agent asks the Python client for a sandbox from the python-sandbox-warmpool. It gets one immediately, runs a command and the sandbox is deleted afterwards.

![Google: Agent Sandbox diagram](../diagrams/23-google-agent-sandbox.svg)

**Think of it:** Kubernetes learns to hand out private computers on request.

**Why it helps:** Declarative, portable sandboxes with warm pools.

**Watch out:** You still own cluster security and node config on self-managed GKE.

## Key facts

| Fact | Meaning |
|---|---|
| Sandbox CRD | stateful singleton pod |
| Warm pool | ms-level assignment |
| gVisor | GKE Sandbox runtime |
| Python SDK | k8s-agent-sandbox |

## How it works

1. Install Agent Sandbox CRDs and controller
2. Define a template and warm pool
3. Client claims a sandbox from the pool
4. Run commands; terminate when done

## Code: `gke_sandbox.py`

```python
from k8s_agent_sandbox import SandboxClient     # pip install k8s-agent-sandbox
from k8s_agent_sandbox.models import SandboxLocalTunnelConnectionConfig

with SandboxClient(connection_config=SandboxLocalTunnelConnectionConfig()) as client:
    sandbox = client.create_sandbox(
        warmpool="python-sandbox-warmpool",
        namespace="default",
        ttl_seconds_after_finished=600)
    print(sandbox.commands.run("python3 -c 'print(2**10)'").stdout)
    sandbox.files.write("notes.txt", "hello")
# sandboxes created by this client are deleted on exit
```

File: [`code/23-google-agent-sandbox/gke_sandbox.py`](../code/23-google-agent-sandbox/gke_sandbox.py)

## Expert tips

- Use GKE Sandbox (gVisor) node pools.
- Set shutdown and TTL policies.
- Add NetworkPolicy for egress.

## Common mistakes

- Running agent pods on default runc nodes.
- No TTL: orphaned sandboxes.
- Warm pools larger than needed.

## Interview question

**What does a SandboxClaim do?**

It requests a sandbox from a template, ideally satisfied instantly by a pre-warmed pod.

---
Source: agent-sandbox.sigs.k8s.io: Python client; GKE Agent Sandbox docs
