# Part 5: Platforms

AWS, Google, Azure, E2B, Daytona, Modal, Vercel and Kubernetes.

<img src="../images/parts/5-platforms.png" width="100%" alt="">

[← Part 4: What agents do inside](4-what-agents-do-inside.md) · [Home](../README.md) · [Part 6: Operating safely →](6-operating-safely.md)

- [AWS: AgentCore sandboxes](#aws-agentcore-sandboxes)
- [Google: Agent Sandbox](#google-agent-sandbox)
- [Azure: dynamic sessions and hosted agents](#azure-dynamic-sessions-and-hosted-agents)
- [E2B, Daytona and Modal](#e2b-daytona-and-modal)
- [Vercel Sandbox and edge options](#vercel-sandbox-and-edge-options)
- [Self-hosted on Kubernetes](#self-hosted-on-kubernetes)

---

## AWS: AgentCore sandboxes

Managed Code Interpreter and Browser in microVMs.

<img src="../diagrams/22-aws-agentcore-sandboxes.svg" width="720" alt="AWS: AgentCore sandboxes: Managed Code Interpreter and Browser in microVMs.">

**In simple words:** AWS AgentCore provides managed sandboxes: a Code Interpreter for running code and a Browser for using websites. AWS runs the infrastructure, and you choose the network mode.

**Example:** Your agent uploads sales.csv to an AgentCore Code Interpreter session and runs pandas code there. The session ends automatically after the timeout.

- **Think of it:** AWS-run lab benches for your agents.
- **Why it helps:** No sandbox infrastructure to run; IAM and VPC built in.
- **Watch out:** Pick the network mode deliberately; sandbox mode is the safest.

<img src="../images/runs/22-aws-agentcore-sandboxes.svg" width="720" alt="agentcore_code.py running, with example output">

<details>
<summary>Copy the code: agentcore_code.py</summary>

```python
from bedrock_agentcore.tools.code_interpreter_client import code_session

with code_session("us-east-1") as ci:
    ci.upload_file("sales.csv", open("sales.csv").read())
    result = ci.execute_code(
        "import pandas as pd\n"
        "print(pd.read_csv('sales.csv').describe())")
    print(result)
```

</details>

[Key facts, steps, tips and mistakes →](../content/22-aws-agentcore-sandboxes.md)

---

## Google: Agent Sandbox

gVisor sandboxes on GKE, or managed on Agent Platform.

<img src="../diagrams/23-google-agent-sandbox.svg" width="720" alt="Google: Agent Sandbox: gVisor sandboxes on GKE, or managed on Agent Platform.">

**In simple words:** Google's Agent Sandbox adds new Kubernetes resources for creating sandboxes. A warm pool keeps sandboxes ready, and gVisor or Kata provides the isolation.

**Example:** Your agent asks the Python client for a sandbox from the python-sandbox-warmpool. It gets one immediately, runs a command and the sandbox is deleted afterwards.

- **Think of it:** Kubernetes learns to hand out private computers on request.
- **Why it helps:** Declarative, portable sandboxes with warm pools.
- **Watch out:** You still own cluster security and node config on self-managed GKE.

<img src="../images/runs/23-google-agent-sandbox.svg" width="720" alt="gke_sandbox.py running, with example output">

<details>
<summary>Copy the code: gke_sandbox.py</summary>

```python
from k8s_agent_sandbox import SandboxClient     # pip install k8s-agent-sandbox
from k8s_agent_sandbox.models import SandboxLocalTunnelConnectionConfig

with SandboxClient(connection_config=SandboxLocalTunnelConnectionConfig()) as client:
    sandbox = client.create_sandbox(
        warmpool="python-sandbox-warmpool",
        namespace="default",
        ttl_seconds_after_finished=600)
    print(sandbox.commands.run("python3 -c 'print(2**10)'").stdout)
    sandbox.files.write("notes.txt", "hello")
# sandboxes created by this client are deleted on exit
```

</details>

[Key facts, steps, tips and mistakes →](../content/23-google-agent-sandbox.md)

---

## Azure: dynamic sessions and hosted agents

Hyper-V sessions for code; VM-isolated sandboxes for agents.

<img src="../diagrams/24-azure-dynamic-sessions-and-hosted-agents.svg" width="720" alt="Azure: dynamic sessions and hosted agents: Hyper-V sessions for code; VM-isolated sandboxes for agents.">

**In simple words:** Azure offers two options: dynamic sessions for running code in Hyper-V sessions, and Foundry hosted agents where each agent session runs in its own isolated sandbox.

**Example:** A web app sends user code to a code interpreter session pool. Each user gets a separate session, and idle sessions are removed automatically.

- **Think of it:** Sealed booths for code, private offices for whole agents.
- **Why it helps:** VM-grade isolation with managed pools.
- **Watch out:** Dynamic sessions are preview; check region and limits.

<img src="../images/runs/24-azure-dynamic-sessions-and-hosted-agents.svg" width="720" alt="azure_session.sh running, with example output">

<details>
<summary>Copy the code: azure_session.sh</summary>

```bash
# Upload a file into a user's session, then run code on it
POOL="https://<REGION>.dynamicsessions.io/subscriptions/<SUB>/resourceGroups/<RG>/sessionPools/<POOL>"
TOKEN=$(az account get-access-token --resource https://dynamicsessions.io --query accessToken -o tsv)

curl -X POST "$POOL/files/upload?api-version=2025-10-02-preview&identifier=user-42" \
  -H "Authorization: Bearer $TOKEN" -F "file=@sales.csv"

curl -X POST "$POOL/executions?api-version=2025-10-02-preview&identifier=user-42" \
  -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" \
  -d '{"properties":{"codeInputType":"inline","executionType":"synchronous",
       "code":"import pandas as pd; print(pd.read_csv(\"/mnt/data/sales.csv\").shape)"}}'
```

</details>

[Key facts, steps, tips and mistakes →](../content/24-azure-dynamic-sessions-and-hosted-agents.md)

---

## E2B, Daytona and Modal

Developer-first sandbox clouds compared.

<img src="../diagrams/25-e2b-daytona-and-modal.svg" width="720" alt="E2B, Daytona and Modal: Developer-first sandbox clouds compared.">

**In simple words:** E2B, Daytona and Modal are cloud services that create sandboxes on demand through an SDK. They differ in isolation type, start time, state features and GPU support.

**Example:** With E2B you call Sandbox.create() and commands.run(). With Daytona you call create() and process.code_run(). With Modal you call Sandbox.create() and exec().

- **Think of it:** Three rental companies: fast hatchback, workshop van, truck with a crane.
- **Why it helps:** Start in minutes without running infrastructure.
- **Watch out:** Measured start times differ from claims; resume can be slower.

<img src="../images/runs/25-e2b-daytona-and-modal.svg" width="720" alt="three_providers.py running, with example output">

<details>
<summary>Copy the code: three_providers.py</summary>

```python
from e2b import Sandbox as E2B
from daytona import Daytona
import modal

# E2B
e = E2B.create(); print(e.commands.run("echo e2b").stdout); e.kill()

# Daytona
d = Daytona().v0.create(); print(d.process.code_run("print('daytona')").result); d.delete()

# Modal
app = modal.App.lookup("agent-sandboxes", create_if_missing=True)
m = modal.Sandbox.create(app=app)
print(m.exec("echo", "modal").stdout.read()); m.terminate()
```

</details>

[Key facts, steps, tips and mistakes →](../content/25-e2b-daytona-and-modal.md)

---

## Vercel Sandbox and edge options

Firecracker microVMs from a TypeScript SDK.

<img src="../diagrams/26-vercel-sandbox-and-edge-options.svg" width="720" alt="Vercel Sandbox and edge options: Firecracker microVMs from a TypeScript SDK.">

**In simple words:** Vercel Sandbox creates Firecracker microVMs from a TypeScript SDK, each with its own kernel. Cloudflare offers sandboxes controlled from its Workers platform.

**Example:** A Next.js app calls Sandbox.create() and runCommand() to run user-submitted Node.js code in a separate microVM.

- **Think of it:** A pop-up workshop next to your web app.
- **Why it helps:** Natural fit for TypeScript agents and web previews.
- **Watch out:** Check regions, limits and network policy for your workload.

<img src="../images/runs/26-vercel-sandbox-and-edge-options.svg" width="720" alt="sandbox.ts running, with example output">

<details>
<summary>Copy the code: sandbox.ts</summary>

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

</details>

[Key facts, steps, tips and mistakes →](../content/26-vercel-sandbox-and-edge-options.md)

---

## Self-hosted on Kubernetes

Run your own sandbox platform with open-source parts.

<img src="../diagrams/27-self-hosted-on-kubernetes.svg" width="720" alt="Self-hosted on Kubernetes: Run your own sandbox platform with open-source parts.">

**In simple words:** You can run sandboxes on your own Kubernetes cluster using open-source parts: the Agent Sandbox controller, gVisor or Kata for isolation, and NetworkPolicy to block outbound traffic.

**Example:** A company keeps all data in its own cluster. It installs Agent Sandbox, adds a gVisor RuntimeClass and a default-deny NetworkPolicy for the sandbox namespace.

- **Think of it:** Building your own secure office block instead of renting.
- **Why it helps:** Data stays in your cluster; no per-sandbox vendor fees.
- **Watch out:** You own patching, capacity and incident response.

<img src="../images/runs/27-self-hosted-on-kubernetes.svg" width="720" alt="deny-egress.yaml running, with example output">

<details>
<summary>Copy the code: deny-egress.yaml</summary>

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

</details>

[Key facts, steps, tips and mistakes →](../content/27-self-hosted-on-kubernetes.md)

---

[← Part 4: What agents do inside](4-what-agents-do-inside.md) · [Home](../README.md) · [Part 6: Operating safely →](6-operating-safely.md)
