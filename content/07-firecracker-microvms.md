---
title: "Firecracker microVMs"
part: "Part 2: Isolation technology"
order: 7
source: "Firecracker getting-started guide; AWS News Blog (2018)"
---

# Firecracker microVMs

*Tiny virtual machines that boot in about 125 ms.*

> **In simple words:** Firecracker creates very small virtual machines, called microVMs. Each one has its own kernel and boots in about 125 milliseconds, using under 5 MiB of extra memory. This gives virtual-machine isolation with nearly container speed.
>
> **Example:** A sandbox service can start a new microVM for every user request. Each request runs in its own kernel, then the microVM is destroyed.

![Firecracker microVMs diagram](../diagrams/07-firecracker-microvms.svg)

**Think of it:** A flat-pack house: a real building, assembled in seconds.

**Why it helps:** VM-grade isolation at near-container speed and density.

**Watch out:** Needs KVM: bare metal or nested virtualisation.

## Key facts

| Fact | Meaning |
|---|---|
| ~125 ms | boot time (AWS) |
| <5 MiB | memory overhead each |
| KVM | hardware virtualisation |
| Rust | small, memory-safe VMM |

## How it works

1. Start the firecracker process with an API socket
2. Set machine size, kernel and root drive
3. Send InstanceStart
4. Guest boots its own Linux kernel

## Code: `firecracker.sh`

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

File: [`code/07-firecracker-microvms/firecracker.sh`](../code/07-firecracker-microvms/firecracker.sh)

## Expert tips

- Use snapshots to skip boot entirely.
- Keep a warm pool sized by Little's Law.
- Run the VMM inside the jailer for defence in depth.

## Common mistakes

- Running without the jailer in production.
- Huge guest images that slow boot.
- No limit on microVMs per host.

## Interview question

**Why are microVMs popular for agents?**

They give each sandbox its own kernel behind hardware virtualisation, yet start in well under a second.

---
Source: Firecracker getting-started guide; AWS News Blog (2018)
