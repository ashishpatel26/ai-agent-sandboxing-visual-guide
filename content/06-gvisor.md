---
title: "gVisor"
part: "Part 2: Isolation technology"
order: 6
source: "gvisor.dev docs: Kubernetes quick start; Kubernetes RuntimeClass docs"
---

# gVisor

*A user-space kernel that answers system calls itself.*

> **In simple words:** gVisor runs a separate kernel written in software, called the Sentry. The program's system calls go to this Sentry instead of the real kernel. The Sentry passes only a small, safe set of calls to the real kernel.
>
> **Example:** In Kubernetes you create a RuntimeClass named gvisor and add runtimeClassName: gvisor to a pod. That pod's code now talks to gVisor, not directly to the host kernel.

![gVisor diagram](../diagrams/06-gvisor.svg)

**Think of it:** An interpreter who translates every request before it reaches the boss.

**Why it helps:** Strong isolation with container-like density and start times.

**Watch out:** Some syscall-heavy workloads run slower.

## Key facts

| Fact | Meaning |
|---|---|
| runsc | gVisor OCI runtime |
| Sentry | implements Linux syscalls |
| RuntimeClass | how Kubernetes selects it |
| GKE Sandbox | managed gVisor |

## How it works

1. Install runsc or enable GKE Sandbox
2. Create a RuntimeClass with handler runsc
3. Set runtimeClassName on agent pods
4. Pods now run under the gVisor kernel

## Code: `gvisor.yaml`

```yaml
apiVersion: node.k8s.io/v1
kind: RuntimeClass
metadata:
  name: gvisor
handler: runsc          # the gVisor runtime on the node
---
apiVersion: v1
kind: Pod
metadata:
  name: agent-code-runner
spec:
  runtimeClassName: gvisor
  containers:
  - name: runner
    image: python:3.12-slim
    command: ["python3", "-c", "print('hello from gVisor')"]
```

File: [`code/06-gvisor/gvisor.yaml`](../code/06-gvisor/gvisor.yaml)

## Expert tips

- Test I/O-heavy tools for performance first.
- Combine with NetworkPolicy for egress.
- Keep runsc updated like any kernel.

## Common mistakes

- Assuming every syscall is supported.
- Mixing trusted and untrusted pods without labels.
- Skipping resource limits because "it's sandboxed".

## Interview question

**How does gVisor isolate?**

Its Sentry kernel handles the app's system calls in user space, exposing only a small set of host syscalls.

---
Source: gvisor.dev docs: Kubernetes quick start; Kubernetes RuntimeClass docs
