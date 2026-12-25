from e2b import Sandbox

sbx = Sandbox.create(
    timeout=600,        # whole sandbox lives at most 10 minutes
    cpu_count=2,
    memory_mb=2048,
)
# Per-command limit (seconds)
result = sbx.commands.run("python3 heavy_task.py", timeout=120)

sbx.set_timeout(900)    # extend if the task legitimately needs more
sbx.kill()
