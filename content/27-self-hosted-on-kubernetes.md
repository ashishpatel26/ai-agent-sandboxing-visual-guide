---
title: "Self-hosted on Kubernetes"
part: "Part 5: Platforms"
order: 27
source: "Kubernetes docs: NetworkPolicy; kubernetes-sigs/agent-sandbox"
---

# Self-hosted on Kubernetes

*Run your own sandbox platform with open-source parts.*

> **In simple words:** You can run sandboxes on your own Kubernetes cluster using open-source parts: the Agent Sandbox controller, gVisor or Kata for isolation, and NetworkPolicy to block outbound traffic.
>
> **Example:** A company keeps all data in its own cluster. It installs Agent Sandbox, adds a gVisor RuntimeClass and a default-deny NetworkPolicy for the sandbox namespace.

![Self-hosted on Kubernetes diagram](../diagrams/27-self-hosted-on-kubernetes.svg)

**Think of it:** Building your own secure office block instead of renting.

**Why it helps:** Data stays in your cluster; no per-sandbox vendor fees.

**Watch out:** You own patching, capacity and incident response.

## Key facts

| Fact | Meaning |
|---|---|
| CRDs | Sandbox, Template, Claim, WarmPool |
| Runtimes | gVisor or Kata |
| Egress | NetworkPolicy |
| Open source | Kubernetes SIG Apps |

## How it works

1. Install Agent Sandbox CRDs and controller
2. Add gVisor or Kata RuntimeClass
3. Apply default-deny NetworkPolicy
4. Create templates and warm pools

## Code: `deny-egress.yaml`

```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: sandbox-default-deny
  namespace: sandboxes
spec:
  podSelector: {}          # every pod in the namespace
  policyTypes: ["Egress"]
  egress:
  - to:                    # allow DNS only
    - namespaceSelector: {}
      podSelector:
        matchLabels: {k8s-app: kube-dns}
    ports:
    - {protocol: UDP, port: 53}
```

File: [`code/27-self-hosted-on-kubernetes/deny-egress.yaml`](../code/27-self-hosted-on-kubernetes/deny-egress.yaml)

## Expert tips

- Dedicated node pools for sandboxes.
- Default-deny egress per namespace.
- Patch runtimes on a schedule.

## Common mistakes

- Sandboxes on the same nodes as core services.
- No egress policy.
- Unpatched runtimes.

## Interview question

**What do you need to self-host agent sandboxes?**

An orchestrator (Agent Sandbox), a strong runtime (gVisor/Kata), network policy, and monitoring.

---
Source: Kubernetes docs: NetworkPolicy; kubernetes-sigs/agent-sandbox
