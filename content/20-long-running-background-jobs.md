---
title: "Long-running background jobs"
part: "Part 4: What agents do inside"
order: 20
source: "Modal docs: Sandboxes; modal SDK (timeout, idle_timeout)"
---

# Long-running background jobs

*Hours-long work without a user watching.*

> **In simple words:** Long-running jobs can take hours. The agent should save its progress regularly so that, if something fails, it can continue from the last saved point.
>
> **Example:** An agent processes 40 batches of data. After each batch it writes a checkpoint. If it fails at batch 27, the new run starts from batch 27.

![Long-running background jobs diagram](../diagrams/20-long-running-background-jobs.svg)

**Think of it:** A night-shift worker who writes notes for the morning crew.

**Why it helps:** Agents can do real batch work: migrations, reports, crawls.

**Watch out:** Long sessions accumulate risk and cost; checkpoint and cap.

## Key facts

| Fact | Meaning |
|---|---|
| Timeout | set for the whole job |
| Checkpoints | durable progress |
| Heartbeats | detect stalls |
| Idempotent | safe to re-run steps |

## How it works

1. Start a sandbox with a long timeout
2. Write progress to durable storage often
3. Emit heartbeats and logs
4. On failure, start fresh and resume

## Code: `long_job.py`

```python
import modal

app = modal.App.lookup("agent-sandboxes", create_if_missing=True)
sb = modal.Sandbox.create(
    app=app,
    image=modal.Image.debian_slim().pip_install("pandas"),
    timeout=4 * 60 * 60,      # up to 4 hours for this job
    idle_timeout=10 * 60,     # stop if idle for 10 minutes
)
proc = sb.exec("python3", "-c", "print('processing batch 1 of 40')")
print(proc.stdout.read())
sb.terminate()
```

File: [`code/20-long-running-background-jobs/long_job.py`](../code/20-long-running-background-jobs/long_job.py)

## Expert tips

- Make every step idempotent.
- Alert if heartbeats stop.
- Split very long jobs into stages.

## Common mistakes

- All progress held only in sandbox memory.
- No maximum run time.
- Silent failures nobody notices.

## Interview question

**How do you make long agent jobs reliable?**

Checkpoint to durable storage, keep steps idempotent, and restart from the last checkpoint on failure.

---
Source: Modal docs: Sandboxes; modal SDK (timeout, idle_timeout)
