---
title: "Namespaces, cgroups and seccomp"
part: "Part 2: Isolation technology"
order: 5
source: "Kubernetes docs: Pod Security Standards, securityContext"
---

# Namespaces, cgroups and seccomp

*The Linux building blocks under every container.*

> **In simple words:** Linux has three built-in controls for limiting a program. Namespaces limit what it can see, cgroups limit how much CPU and memory it can use, and seccomp limits which system calls it can make. Containers use all three, but all containers still share one host kernel.
>
> **Example:** A container can be limited to 1 CPU and 1 GB of memory and blocked from loading kernel modules. But if the shared kernel has a security bug, code in the container may still reach the host.

![Namespaces, cgroups and seccomp diagram](../diagrams/05-namespaces-cgroups-and-seccomp.svg)

**Think of it:** Blinkers, a ration card and a list of allowed words.

**Why it helps:** Basic limits on visibility, resources and system calls.

**Watch out:** A kernel bug bypasses all three.

## Key facts

| Fact | Meaning |
|---|---|
| Namespaces | pid, net, mount, user... |
| cgroups | CPU, memory, pids limits |
| seccomp | syscall allowlist |
| Shared | one kernel for all |

## How it works

1. Namespaces hide other processes and files
2. cgroups cap CPU, memory and process count
3. seccomp blocks dangerous syscalls
4. All rely on the host kernel staying secure

## Code: `hardened-pod.yaml`

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: agent-job
spec:
  containers:
  - name: main
    image: python:3.12-slim
    securityContext:
      runAsNonRoot: true
      runAsUser: 10001
      allowPrivilegeEscalation: false
      readOnlyRootFilesystem: true
      capabilities: {drop: ["ALL"]}
      seccompProfile: {type: RuntimeDefault}
    resources:
      limits: {cpu: "1", memory: 1Gi}
```

File: [`code/05-namespaces-cgroups-and-seccomp/hardened-pod.yaml`](../code/05-namespaces-cgroups-and-seccomp/hardened-pod.yaml)

## Expert tips

- Run as non-root with a read-only root filesystem.
- Drop all Linux capabilities you do not need.
- Use these inside a VM, not instead of one.

## Common mistakes

- Privileged containers.
- Mounting the Docker socket.
- No memory limit: one job kills the node.

## Interview question

**Why are containers not enough for untrusted code?**

They share the host kernel; a kernel exploit escapes every namespace and cgroup at once.

---
Source: Kubernetes docs: Pod Security Standards, securityContext
