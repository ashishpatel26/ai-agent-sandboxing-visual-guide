from bedrock_agentcore.identity.auth import requires_access_token

# The token is fetched from the AgentCore token vault at call time,
# in your tool code, never placed inside the code sandbox.
@requires_access_token(
    provider_name="github-provider",
    scopes=["repo"],
    auth_flow="M2M",
)
async def open_issue(title: str, *, access_token: str):
    ...  # call the GitHub API with access_token
