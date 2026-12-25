---
title: "Snapshots and warm pools"
part: "Part 3: Building blocks"
order: 14
source: "Kubernetes Agent Sandbox API reference (agent-sandbox.sigs.k8s.io)"
---

# Snapshots and warm pools

*Skip setup time by starting from a prepared state.*

> **In simple words:** A snapshot saves a sandbox's prepared state so new sandboxes can start from it. A warm pool keeps a few sandboxes already running. Both remove setup time.
>
> **Example:** Installing libraries takes 40 seconds. You do it once, take a snapshot, and keep 5 sandboxes started from it. New requests get a ready sandbox in milliseconds.

![Snapshots and warm pools diagram](../diagrams/14-snapshots-and-warm-pools.svg)

**Think of it:** Pre-heated ovens in a busy bakery.

**Why it helps:** Interactive agents feel instant.

**Watch out:** Idle pool members cost money; size carefully.

## Key facts

| Fact | Meaning |
|---|---|
| Snapshot | saved filesystem / memory |
| Warm pool | pre-started sandboxes |
| Little's Law | pool ≥ rate × latency |
| Fork | parallel copies |

## How it works

1. Build an image with all dependencies
2. Snapshot after slow setup
3. Keep a pool of ready sandboxes
4. Refill the pool as sandboxes are taken

## Code: `warmpool.yaml`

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

File: [`code/14-snapshots-and-warm-pools/warmpool.yaml`](../code/14-snapshots-and-warm-pools/warmpool.yaml)

## Expert tips

- Size pools from peak creation rate.
- Rebuild snapshots when dependencies change.
- Scale pools down at night.

## Common mistakes

- Huge pools that sit idle.
- Snapshots containing secrets.
- Forgetting to refresh stale snapshots.

## Interview question

**How big should a warm pool be?**

At least creation rate times start latency (Little's Law), plus headroom for bursts.

---
Source: Kubernetes Agent Sandbox API reference (agent-sandbox.sigs.k8s.io)
