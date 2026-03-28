import asyncio
import os
from dotenv import load_dotenv
from langchain_aws import ChatBedrock
from langchain_core.messages import HumanMessage

from tools.mcp_client import build_mcp_client, get_tools
from graph.graph import build_graph

load_dotenv()

# Fill in your inputs here
REPO_OWNER = "manus18"
REPO_NAME  = "GitHub-issue-analyzer-and-email-notifier-system"
DEV_EMAIL  = "monukb18@gmail.com"


async def main():
    print("Starting pipeline...")
    print(f"Repository : {REPO_OWNER}/{REPO_NAME}")
    print(f"Recipient  : {DEV_EMAIL}")
    print()

    llm = ChatBedrock(model="us.anthropic.claude-haiku-4-5-20251001-v1:0")

    client = await build_mcp_client(
        github_token = os.getenv("GITHUB_TOKEN", ""),
        composio_key = os.getenv("COMPOSIO_API_KEY", ""),
        composio_url = os.getenv("COMPOSIO_URL", ""),
    )

    github_tools, composio_tools = await get_tools(client)
    print(f"GitHub tools  : {[t.name for t in github_tools]}")
    print(f"Composio tools: {[t.name for t in composio_tools]}")
    print()

    graph = build_graph(llm, github_tools, composio_tools, DEV_EMAIL)

    initial_state = {
        "messages": [
            HumanMessage(
                content=f"Fetch the latest open issue from the repository {REPO_OWNER}/{REPO_NAME}."
            )
        ],
        "repo_owner":   None,
        "repo_name":    None,
        "issue_number": None,
        "issue_title":  None,
        "issue_body":   None,
        "issue_url":    None,
        "issue_type":   None,
        "priority":     None,
        "summary":      None,
        "dev_email":    None,
        "email_status": None,
    }

    result = await graph.ainvoke(initial_state)

    print("=" * 60)
    print("PIPELINE COMPLETE")
    print("=" * 60)
    for msg in result.get("messages", []):
        if hasattr(msg, "content") and msg.content:
            print(msg.content)
            print("-" * 60)

    print(f"\nEmail status: {result.get('email_status', 'unknown')}")


if __name__ == "__main__":
    asyncio.run(main())
