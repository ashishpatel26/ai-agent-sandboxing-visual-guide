---
title: "Kata Containers"
part: "Part 2: Isolation technology"
order: 8
source: "Kata Containers docs: kata-deploy; Kubernetes RuntimeClass"
---

# Kata Containers

*Each pod runs inside its own lightweight VM.*

> **In simple words:** Kata Containers run each container inside its own lightweight virtual machine. You still use normal container images and Kubernetes, but each pod gets a separate kernel.
>
> **Example:** Setting runtimeClassName: kata-qemu on a pod makes Kubernetes start that pod inside a small VM instead of a plain container.

![Kata Containers diagram](../diagrams/08-kata-containers.svg)

**Think of it:** A shipping container that is secretly its own little building.

**Why it helps:** Keep Kubernetes tooling while getting VM isolation.

**Watch out:** Nodes need virtualisation support and more memory per pod.

## Key facts

| Fact | Meaning |
|---|---|
| VM per pod | separate guest kernel |
| kata-deploy | installs runtime classes |
| kata-fc | Firecracker-backed class |
| OCI | standard container images |

## How it works

1. Install Kata with kata-deploy
2. It registers runtime classes such as kata-qemu
3. Pods select one with runtimeClassName
4. Each pod boots in its own lightweight VM

## Code: `kata-pod.yaml`

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: agent-in-vm
spec:
  runtimeClassName: kata-qemu    # created by kata-deploy
  containers:
  - name: worker
    image: python:3.12-slim
    command: ["python3", "-c", "import platform; print(platform.release())"]
    resources:
      limits: {cpu: "1", memory: 1Gi}
```

File: [`code/08-kata-containers/kata-pod.yaml`](../code/08-kata-containers/kata-pod.yaml)

## Expert tips

- Benchmark start time with your images.
- Pick the hypervisor per need: qemu for features, fc for speed.
- Label nodes that support Kata.

## Common mistakes

- Scheduling Kata pods on nodes without virtualisation.
- Forgetting per-pod memory overhead.
- Mixing classes without clear rules.

## Interview question

**Kata vs gVisor?**

Kata gives each pod a real guest kernel in a VM; gVisor re-implements the kernel in user space without a VM.

---
Source: Kata Containers docs: kata-deploy; Kubernetes RuntimeClass
