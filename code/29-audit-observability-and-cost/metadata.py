from e2b import Sandbox

sbx = Sandbox.create(
    metadata={"user_id": "u-42", "task": "monthly-report", "run_id": "r-9f3"},
)
print(sbx.get_info())        # includes metadata and start time
print(sbx.get_metrics())     # CPU and memory samples

# Find this user's sandboxes later
for info in Sandbox.list(query={"metadata": {"user_id": "u-42"}}).next_items():
    print(info.sandbox_id)
sbx.kill()
