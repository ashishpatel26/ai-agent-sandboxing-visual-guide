import modal

app = modal.App.lookup("agent-sandboxes", create_if_missing=True)

# Fully offline sandbox
offline = modal.Sandbox.create(app=app, block_network=True)

# Only selected networks reachable
limited = modal.Sandbox.create(
    app=app,
    cidr_allowlist=["151.101.0.0/16"],   # example range for a package mirror
)
print(limited.exec("python3", "-c", "print('ok')").stdout.read())
offline.terminate(); limited.terminate()
