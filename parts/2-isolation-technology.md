# Part 2: Isolation technology

The walls: containers, gVisor, microVMs and full VMs.

<img src="../images/parts/2-isolation-technology.png" width="100%" alt="">

[← Part 1: Why sandboxes](1-why-sandboxes.md) · [Home](../README.md) · [Part 3: Building blocks →](3-building-blocks.md)

- [Namespaces, cgroups and seccomp](#namespaces-cgroups-and-seccomp)
- [gVisor](#gvisor)
- [Firecracker microVMs](#firecracker-microvms)
- [Kata Containers](#kata-containers)
- [Hyper-V session sandboxes](#hyper-v-session-sandboxes)

---

## Namespaces, cgroups and seccomp

The Linux building blocks under every container.

<img src="../diagrams/05-namespaces-cgroups-and-seccomp.svg" width="720" alt="Namespaces, cgroups and seccomp: The Linux building blocks under every container.">

**In simple words:** Linux has three built-in controls for limiting a program. Namespaces limit what it can see, cgroups limit how much CPU and memory it can use, and seccomp limits which system calls it can make. Containers use all three, but all containers still share one host kernel.

**Example:** A container can be limited to 1 CPU and 1 GB of memory and blocked from loading kernel modules. But if the shared kernel has a security bug, code in the container may still reach the host.

- **Think of it:** Blinkers, a ration card and a list of allowed words.
- **Why it helps:** Basic limits on visibility, resources and system calls.
- **Watch out:** A kernel bug bypasses all three.

<img src="../images/runs/05-namespaces-cgroups-and-seccomp.svg" width="720" alt="hardened-pod.yaml running, with example output">

<details>
<summary>Copy the code: hardened-pod.yaml</summary>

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

</details>

[Key facts, steps, tips and mistakes →](../content/05-namespaces-cgroups-and-seccomp.md)

---

## gVisor

A user-space kernel that answers system calls itself.

<img src="../diagrams/06-gvisor.svg" width="720" alt="gVisor: A user-space kernel that answers system calls itself.">

**In simple words:** gVisor runs a separate kernel written in software, called the Sentry. The program's system calls go to this Sentry instead of the real kernel. The Sentry passes only a small, safe set of calls to the real kernel.

**Example:** In Kubernetes you create a RuntimeClass named gvisor and add runtimeClassName: gvisor to a pod. That pod's code now talks to gVisor, not directly to the host kernel.

- **Think of it:** An interpreter who translates every request before it reaches the boss.
- **Why it helps:** Strong isolation with container-like density and start times.
- **Watch out:** Some syscall-heavy workloads run slower.

<img src="../images/runs/06-gvisor.svg" width="720" alt="gvisor.yaml running, with example output">

<details>
<summary>Copy the code: gvisor.yaml</summary>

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

</details>

[Key facts, steps, tips and mistakes →](../content/06-gvisor.md)

---

## Firecracker microVMs

Tiny virtual machines that boot in about 125 ms.

<img src="../diagrams/07-firecracker-microvms.svg" width="720" alt="Firecracker microVMs: Tiny virtual machines that boot in about 125 ms.">

**In simple words:** Firecracker creates very small virtual machines, called microVMs. Each one has its own kernel and boots in about 125 milliseconds, using under 5 MiB of extra memory. This gives virtual-machine isolation with nearly container speed.

**Example:** A sandbox service can start a new microVM for every user request. Each request runs in its own kernel, then the microVM is destroyed.

- **Think of it:** A flat-pack house: a real building, assembled in seconds.
- **Why it helps:** VM-grade isolation at near-container speed and density.
- **Watch out:** Needs KVM: bare metal or nested virtualisation.

<img src="../images/runs/07-firecracker-microvms.svg" width="720" alt="firecracker.sh running, with example output">

<details>
<summary>Copy the code: firecracker.sh</summary>

```bash
API=/tmp/firecracker.socket
# 1. Size the microVM
curl --unix-socket $API -X PUT http://localhost/machine-config \
  -H "Content-Type: application/json" \
  -d '{"vcpu_count": 1, "mem_size_mib": 512}'
# 2. Kernel and root filesystem
curl --unix-socket $API -X PUT http://localhost/boot-source \
  -d '{"kernel_image_path": "vmlinux", "boot_args": "console=ttyS0"}'
curl --unix-socket $API -X PUT http://localhost/drives/rootfs \
  -d '{"drive_id": "rootfs", "path_on_host": "rootfs.ext4",
       "is_root_device": true, "is_read_only": false}'
# 3. Boot
curl --unix-socket $API -X PUT http://localhost/actions \
  -d '{"action_type": "InstanceStart"}'
```

</details>

[Key facts, steps, tips and mistakes →](../content/07-firecracker-microvms.md)

---

## Kata Containers

Each pod runs inside its own lightweight VM.

<img src="../diagrams/08-kata-containers.svg" width="720" alt="Kata Containers: Each pod runs inside its own lightweight VM.">

**In simple words:** Kata Containers run each container inside its own lightweight virtual machine. You still use normal container images and Kubernetes, but each pod gets a separate kernel.

**Example:** Setting runtimeClassName: kata-qemu on a pod makes Kubernetes start that pod inside a small VM instead of a plain container.

- **Think of it:** A shipping container that is secretly its own little building.
- **Why it helps:** Keep Kubernetes tooling while getting VM isolation.
- **Watch out:** Nodes need virtualisation support and more memory per pod.

<img src="../images/runs/08-kata-containers.svg" width="720" alt="kata-pod.yaml running, with example output">

<details>
<summary>Copy the code: kata-pod.yaml</summary>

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

</details>

[Key facts, steps, tips and mistakes →](../content/08-kata-containers.md)

---

## Hyper-V session sandboxes

Azure runs every session in its own Hyper-V boundary.

<img src="../diagrams/09-hyper-v-session-sandboxes.svg" width="720" alt="Hyper-V session sandboxes: Azure runs every session in its own Hyper-V boundary.">

**In simple words:** Azure dynamic sessions run each session in its own Hyper-V virtual machine. Azure keeps a pool of ready sessions, so a new session is assigned in under a second. Idle sessions are deleted.

**Example:** Your app sends code with identifier=user-42. Azure runs it in user-42's own session. A request for user-43 goes to a different, isolated session.

- **Think of it:** A row of sealed booths; each customer gets a fresh one.
- **Why it helps:** Full VM isolation for hostile multi-tenant code.
- **Watch out:** Each execution is time-limited; design jobs accordingly.

<img src="../images/runs/09-hyper-v-session-sandboxes.svg" width="720" alt="execute.sh running, with example output">

<details>
<summary>Copy the code: execute.sh</summary>

```bash
POOL="https://<REGION>.dynamicsessions.io/subscriptions/<SUB>/resourceGroups/<RG>/sessionPools/<POOL>"
TOKEN=$(az account get-access-token --resource https://dynamicsessions.io --query accessToken -o tsv)

curl -X POST "$POOL/executions?api-version=2025-10-02-preview&identifier=user-42" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"properties": {"codeInputType": "inline",
                      "executionType": "synchronous",
                      "code": "print(sum(range(10)))"}}'
```

</details>

[Key facts, steps, tips and mistakes →](../content/09-hyper-v-session-sandboxes.md)

---

[← Part 1: Why sandboxes](1-why-sandboxes.md) · [Home](../README.md) · [Part 3: Building blocks →](3-building-blocks.md)
