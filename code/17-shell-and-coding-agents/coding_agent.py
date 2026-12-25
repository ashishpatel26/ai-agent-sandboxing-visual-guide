from daytona import Daytona          # pip install "daytona[v0-sdk]"

daytona = Daytona()                  # reads DAYTONA_API_KEY
sandbox = daytona.v0.create()

sandbox.git.clone("https://github.com/octocat/Hello-World.git", "repo")
result = sandbox.process.exec("cd repo && ls -la && git log --oneline -3")
print(result.result)

sandbox.delete()
