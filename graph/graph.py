from langgraph.graph import StateGraph, END
from graph.state import AgentState
from agents.github_agent import build_github_agent
from agents.analyzer_agent import build_analyzer_agent
from agents.email_agent import build_email_agent


def build_graph(llm, github_tools: list, composio_tools: list, dev_email: str):
    github_agent   = build_github_agent(llm, github_tools)
    analyzer_agent = build_analyzer_agent(llm, dev_email)
    email_agent    = build_email_agent(llm, composio_tools)

    g = StateGraph(AgentState)

    g.add_node("github_agent",   github_agent)
    g.add_node("analyzer_agent", analyzer_agent)
    g.add_node("email_agent",    email_agent)

    g.set_entry_point("github_agent")
    g.add_edge("github_agent",   "analyzer_agent")
    g.add_edge("analyzer_agent", "email_agent")
    g.add_edge("email_agent",    END)

    return g.compile()
