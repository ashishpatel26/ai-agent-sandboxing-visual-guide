---
title: "Choosing a sandbox"
part: "Part 1: Why sandboxes"
order: 4
source: "Independent benchmark (LogRocket, 2026); provider docs"
---

# Choosing a sandbox

*Five questions decide almost every choice.*

> **In simple words:** To choose a sandbox, decide five things: how strong the isolation must be, how fast it must start, whether it must keep state between uses, whether it runs in your cloud or a vendor's, and how you will pay.
>
> **Example:** A chat assistant that runs short Python snippets needs fast start and strong isolation, but not long sessions. A coding agent that works for hours needs long sessions and the ability to pause.

![Choosing a sandbox diagram](../diagrams/04-choosing-a-sandbox.svg)

**Think of it:** Choosing a car: city, highway or off-road.

**Why it helps:** Stops you picking by hype.

**Watch out:** Vendor start times are best cases; measure your own.

## Key facts

| Fact | Meaning |
|---|---|
| 5 axes | isolation, start, state, place, price |
| ~0.7 s | measured create time, fast platforms |
| Resume | often slower than create |
| BYOC | for data residency |

## How it works

1. Write down the workload's threat level
2. Set start-time and session-length needs
3. Decide managed vs self-hosted
4. Benchmark two finalists with your workload

## Expert checklist

- [ ] Isolation level matches threat
- [ ] Cold start and resume measured
- [ ] Session length and persistence fit
- [ ] Network controls available
- [ ] Cost modelled with idle time

## Expert tips

- Benchmark with your own image and code.
- Price idle time: agents wait on models a lot.
- Prefer open standards to ease switching.

## Common mistakes

- Choosing on one benchmark number.
- Ignoring pause and resume costs.
- Lock-in through proprietary APIs everywhere.

## Interview question

**What matters more, create or resume time?**

For stateful agents, resume time, because it is paid every time the agent comes back.

---
Source: Independent benchmark (LogRocket, 2026); provider docs
