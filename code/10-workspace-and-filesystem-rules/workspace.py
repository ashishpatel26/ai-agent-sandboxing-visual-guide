from e2b import Sandbox

sbx = Sandbox.create()
# Copy in only what the task needs
sbx.files.write("/home/user/work/data.csv", open("data.csv").read())

sbx.commands.run("cd /home/user/work && python3 -c \"import csv; print(sum(1 for _ in open('data.csv')))\"")

# Copy results out explicitly, then destroy
report = sbx.files.read("/home/user/work/data.csv")
sbx.kill()
