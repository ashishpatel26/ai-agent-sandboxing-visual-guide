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
