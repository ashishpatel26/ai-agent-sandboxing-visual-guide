import { Sandbox } from "@vercel/sandbox";

await using sandbox = await Sandbox.create({
  resources: { vcpus: 2 },
  timeout: 5 * 60 * 1000,          // milliseconds
});

const cmd = await sandbox.runCommand({ cmd: "node", args: ["-e", "console.log(6*7)"] });
console.log(await cmd.stdout());
// sandbox stops automatically at the end of scope
