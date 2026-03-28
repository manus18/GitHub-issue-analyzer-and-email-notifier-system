import json
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from graph.state import AgentState
from graph.prompt import ANALYZER_SYSTEM


def build_analyzer_agent(llm, dev_email: str):
    async def analyzer_agent(state: AgentState) -> dict:
        issue_content = (
            f"Title: {state.get('issue_title', 'No title')}\n\n"
            f"Body:\n{state.get('issue_body', 'No body')}"
        )

        messages = [
            SystemMessage(content=ANALYZER_SYSTEM),
            HumanMessage(content=issue_content),
        ]

        response = await llm.ainvoke(messages)

        raw = response.content
        try:
            data = json.loads(raw[raw.index("{") : raw.rindex("}") + 1])
        except Exception:
            data = {}

        issue_type = data.get("issue_type", "other")
        priority   = data.get("priority",   "low")
        summary    = data.get("summary",    "No summary available.")

        result_msg = AIMessage(
            content=(
                f"Analyzer Agent - Analysis complete\n"
                f"Type     : {issue_type}\n"
                f"Priority : {priority}\n"
                f"Summary  : {summary}\n"
                f"Dev email: {dev_email}"
            )
        )

        return {
            "messages":   [result_msg],
            "issue_type": issue_type,
            "priority":   priority,
            "summary":    summary,
            "dev_email":  dev_email,
        }

    return analyzer_agent
