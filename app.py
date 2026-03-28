import asyncio
import os
import streamlit as st
from dotenv import load_dotenv
from langchain_aws import ChatBedrock
from langchain_core.messages import HumanMessage

from tools.mcp_client import build_mcp_client, get_tools
from graph.graph import build_graph

load_dotenv()

st.set_page_config(page_title="GitHub Issue Analyzer", layout="centered")
st.title("GitHub Issue Analyzer")
st.caption("Fetches a GitHub issue, analyzes it, and sends a summary email.")
st.divider()

st.subheader("Inputs")

col1, col2 = st.columns(2)
with col1:
    repo_owner = st.text_input("Repository Owner", placeholder="e.g. langchain-ai")
with col2:
    repo_name = st.text_input("Repository Name", placeholder="e.g. langchain")

dev_email = st.text_input("Developer Email", placeholder="you@example.com")

run_button = st.button(
    "Run Pipeline",
    type="primary",
    disabled=not (repo_owner and repo_name and dev_email),
    use_container_width=True,
)


async def run_pipeline(repo_owner: str, repo_name: str, dev_email: str) -> dict:
    llm = ChatBedrock(model="us.anthropic.claude-haiku-4-5-20251001-v1:0")

    client = await build_mcp_client(
        github_token = os.getenv("GITHUB_TOKEN", ""),
        composio_key = os.getenv("COMPOSIO_API_KEY", ""),
        composio_url = os.getenv("COMPOSIO_URL", ""),
    )
    github_tools, composio_tools = await get_tools(client)

    graph = build_graph(llm, github_tools, composio_tools, dev_email)

    initial_state = {
        "messages": [
            HumanMessage(
                content=f"Fetch the latest open issue from the repository {repo_owner}/{repo_name}."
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

    return await graph.ainvoke(initial_state)


if run_button:
    st.divider()

    with st.status("Running pipeline...", expanded=True) as status:
        st.write("Connecting to MCP servers...")
        st.write("Running agents: GitHub -> Analyzer -> Email...")
        result = asyncio.run(run_pipeline(repo_owner, repo_name, dev_email))
        status.update(label="Pipeline complete.", state="complete")

    if not result:
        st.error("Pipeline returned no result.")
    else:
        col_a, col_b, col_c = st.columns(3)
        col_a.metric("Type",     result.get("issue_type",   "N/A").capitalize())
        col_b.metric("Priority", result.get("priority",     "N/A").capitalize())
        col_c.metric("Email",    result.get("email_status", "N/A").capitalize())

        if result.get("issue_url"):
            st.markdown(f"Issue: [{result['issue_url']}]({result['issue_url']})")

        st.divider()

        if result.get("summary"):
            st.subheader("Summary")
            st.write(result["summary"])

        tab1, tab2 = st.tabs(["Agent Outputs", "Raw Issue"])

        with tab1:
            for msg in result.get("messages", []):
                if hasattr(msg, "content") and msg.content:
                    st.code(msg.content, language=None)

        with tab2:
            st.code(result.get("issue_body", "No issue body available."), language=None)

        st.divider()

        email_status = result.get("email_status", "unknown")
        if email_status == "sent":
            st.success(f"Report sent to {dev_email}")
        elif email_status == "failed":
            st.error("Email failed to send.")
        else:
            st.warning(f"Email status: {email_status}")
