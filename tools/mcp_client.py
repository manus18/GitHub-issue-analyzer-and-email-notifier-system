from langchain_mcp_adapters.client import MultiServerMCPClient


async def build_mcp_client(github_token: str, composio_key: str, composio_url: str) -> MultiServerMCPClient:
    client = MultiServerMCPClient(
        {
            "github": {
                "url": "https://api.githubcopilot.com/mcp/",
                "transport": "http",
                "headers": {"Authorization": f"Bearer {github_token}"},
            },
            "composio": {
                "url": composio_url,
                "transport": "http",
                "headers": {"x-api-key": composio_key},
            },
        }
    )
    return client


async def get_tools(client: MultiServerMCPClient):
    all_tools = await client.get_tools()

    github_tools = [
        t for t in all_tools
        if "github" in t.name.lower() or getattr(t, "server", "") == "github"
    ]

    composio_tools = [
        t for t in all_tools
        if "gmail" in t.name.lower()
        or "email" in t.name.lower()
        or "send"  in t.name.lower()
    ]

    # Debug: print available tools
    print(f"✓ Total tools retrieved: {len(all_tools)}")
    print(f"✓ GitHub tools: {len(github_tools)} - {[t.name for t in github_tools]}")
    print(f"✓ Email/Composio tools: {len(composio_tools)} - {[t.name for t in composio_tools]}")
    if not composio_tools:
        print("⚠ No email tools found. Verify Composio API key and URL in .env")

    return github_tools, composio_tools
