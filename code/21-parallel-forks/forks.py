from e2b import Sandbox

base = Sandbox.create()
base.commands.run("git clone https://github.com/octocat/Hello-World.git /home/user/repo")

forks = [f for f in base.fork(count=3) if not isinstance(f, Exception)]
for i, sbx in enumerate(forks):   # copies of the prepared state
    out = sbx.commands.run(f"cd /home/user/repo && echo plan-{i} && ls")
    print(i, out.exit_code)

for sbx in forks + [base]:
    sbx.kill()
