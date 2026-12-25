from e2b import Sandbox            # pip install e2b

# Needs E2B_API_KEY in the environment
sandbox = Sandbox.create(timeout=300)          # seconds until auto-kill
result = sandbox.commands.run("uname -a && python3 --version")
print(result.stdout)
sandbox.kill()                                 # destroy it when done
