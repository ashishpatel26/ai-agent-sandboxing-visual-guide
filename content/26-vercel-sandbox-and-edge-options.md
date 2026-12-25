---
title: "Vercel Sandbox and edge options"
part: "Part 5: Platforms"
order: 26
source: "Vercel Sandbox docs; @vercel/sandbox type definitions"
---

# Vercel Sandbox and edge options

*Firecracker microVMs from a TypeScript SDK.*

> **In simple words:** Vercel Sandbox creates Firecracker microVMs from a TypeScript SDK, each with its own kernel. Cloudflare offers sandboxes controlled from its Workers platform.
>
> **Example:** A Next.js app calls Sandbox.create() and runCommand() to run user-submitted Node.js code in a separate microVM.

![Vercel Sandbox and edge options diagram](../diagrams/26-vercel-sandbox-and-edge-options.svg)

**Think of it:** A pop-up workshop next to your web app.

**Why it helps:** Natural fit for TypeScript agents and web previews.

**Watch out:** Check regions, limits and network policy for your workload.

## Key facts

| Fact | Meaning |
|---|---|
| Firecracker | own kernel per sandbox |
| TS SDK | @vercel/sandbox |
| Snapshots | filesystem snapshots |
| Cloudflare | sandboxes driven from Workers |

## How it works

1. Create a sandbox with resources and timeout
2. Run commands and write files
3. Expose a port for previews
4. Stop the sandbox when done

## Code: `sandbox.ts`

```typescript
import { Sandbox } from "@vercel/sandbox";

await using sandbox = await Sandbox.create({
  resources: { vcpus: 2 },
  timeout: 5 * 60 * 1000,          // milliseconds
});

const cmd = await sandbox.runCommand({ cmd: "node", args: ["-e", "console.log(6*7)"] });
console.log(await cmd.stdout());
// sandbox stops automatically at the end of scope
```

File: [`code/26-vercel-sandbox-and-edge-options/sandbox.ts`](../code/26-vercel-sandbox-and-edge-options/sandbox.ts)

## Expert tips

- Use `await using` so sandboxes stop automatically.
- Set vCPUs and timeout explicitly.
- Keep secrets out of commands.

## Common mistakes

- No timeout.
- Long-lived preview URLs for sensitive apps.
- Assuming edge sandboxes support GPUs.

## Interview question

**Why might a web team pick Vercel Sandbox?**

It is a TypeScript-native microVM sandbox close to their existing web deployment workflow.

---
Source: Vercel Sandbox docs; @vercel/sandbox type definitions
