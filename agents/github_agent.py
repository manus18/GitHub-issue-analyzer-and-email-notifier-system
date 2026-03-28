import json
from langchain_core.messages import SystemMessage, AIMessage, ToolMessage
from graph.state import AgentState
from graph.prompt import GITHUB_SYSTEM


def build_github_agent(llm, github_tools: list):
    github_llm = llm.bind_tools(github_tools)
    tools_by_name = {t.name: t for t in github_tools}

    async def github_agent(state: AgentState) -> dict:
        messages = [SystemMessage(content=GITHUB_SYSTEM), *state["messages"]]

        while True:
            response = await github_llm.ainvoke(messages)
            messages.append(response)
            if not response.tool_calls:
                break
            for tool_call in response.tool_calls:
                tool = tools_by_name.get(tool_call["name"])
                if tool:
                    tool_output = await tool.ainvoke(tool_call["args"])
                    messages.append(
                        ToolMessage(
                            content=str(tool_output),
                            tool_call_id=tool_call["id"],
                        )
                    )

        raw = response.content
        try:
            data = json.loads(raw[raw.index("{") : raw.rindex("}") + 1])
        except Exception:
            data = {}

        result_msg = AIMessage(
            content=(
                f"GitHub Agent - Issue fetched\n"
                f"Repo  : {data.get('repo_owner', 'unknown')}/{data.get('repo_name', 'manus18')}\n"
                f"Issue : #{data.get('issue_number', 'unknown')}\n"
                f"Title : {data.get('issue_title', 'unknown')}\n"
                f"URL   : {data.get('issue_url', 'unknown')}"
            )
        )

        return {
            "messages":     [result_msg],
            "repo_owner":   data.get("repo_owner"),
            "repo_name":    data.get("repo_name"),
            "issue_number": data.get("issue_number"),
            "issue_title":  data.get("issue_title"),
            "issue_body":   data.get("issue_body"),
            "issue_url":    data.get("issue_url"),
        }

    return github_agent