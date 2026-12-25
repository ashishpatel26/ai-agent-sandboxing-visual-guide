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
