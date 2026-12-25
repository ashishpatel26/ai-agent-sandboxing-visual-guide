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
