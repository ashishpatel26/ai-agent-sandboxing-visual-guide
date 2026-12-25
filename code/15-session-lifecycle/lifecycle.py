from e2b import Sandbox

sbx = Sandbox.create(timeout=900)
sbx.commands.run("echo step-1 > /tmp/progress")
sandbox_id = sbx.sandbox_id
sbx.pause()                        # saves filesystem and memory

# ...later, maybe from another process
sbx = Sandbox.connect(sandbox_id)  # resumes the paused sandbox
print(sbx.commands.run("cat /tmp/progress").stdout)
sbx.kill()
