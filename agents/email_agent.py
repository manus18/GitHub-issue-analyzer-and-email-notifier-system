from langchain_core.messages import SystemMessage, HumanMessage, AIMessage, ToolMessage
from graph.state import AgentState
from graph.prompt import EMAIL_SUBJECT_TEMPLATE, EMAIL_BODY_TEMPLATE

EMAIL_SYSTEM = """You are an email assistant.
Send an email using the available Gmail tools exactly as instructed.
After sending, confirm with a short message."""


def build_email_agent(llm, composio_tools: list):
    email_llm = llm.bind_tools(composio_tools)
    tools_by_name = {t.name: t for t in composio_tools}

    async def email_agent(state: AgentState) -> dict:
        issue_type = state.get("issue_type", "other")
        priority   = state.get("priority",   "low")

        subject = EMAIL_SUBJECT_TEMPLATE.format(
            priority_upper   = priority.upper(),
            issue_type_upper = issue_type.capitalize(),
            repo_owner       = state.get("repo_owner",   "unknown"),
            repo_name        = state.get("repo_name",    "unknown"),
            issue_number     = state.get("issue_number", "unknown"),
        )

        body = EMAIL_BODY_TEMPLATE.format(
            repo_owner   = state.get("repo_owner",   "unknown"),
            repo_name    = state.get("repo_name",    "unknown"),
            issue_number = state.get("issue_number", "unknown"),
            issue_url    = state.get("issue_url",    "unknown"),
            issue_title  = state.get("issue_title",  "unknown"),
            issue_type   = issue_type,
            priority     = priority,
            summary      = state.get("summary",    "No summary available."),
            issue_body   = state.get("issue_body", "No body available."),
        )

        send_instruction = (
            f"Send an email with the following details:\n"
            f"To: {state.get('dev_email')}\n"
            f"Subject: {subject}\n"
            f"Body:\n{body}"
        )

        messages = [
            SystemMessage(content=EMAIL_SYSTEM),
            HumanMessage(content=send_instruction),
        ]

        while True:
            response = await email_llm.ainvoke(messages)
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

        email_status = (
            "sent"
            if "sent" in response.content.lower() or "success" in response.content.lower()
            else "failed"
        )

        result_msg = AIMessage(
            content=(
                f"Email Agent - Mail {email_status}\n"
                f"To      : {state.get('dev_email')}\n"
                f"Subject : {subject}\n"
                f"Status  : {email_status}"
            )
        )

        return {
            "messages":     [result_msg],
            "email_status": email_status,
        }

    return email_agent