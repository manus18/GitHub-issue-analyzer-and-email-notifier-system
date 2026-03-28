from typing import Annotated, Optional
from typing_extensions import TypedDict
from langgraph.graph.message import add_messages


class AgentState(TypedDict):
    messages:     Annotated[list, add_messages]
    repo_owner:   Optional[str]
    repo_name:    Optional[str]
    issue_number: Optional[int]
    issue_title:  Optional[str]
    issue_body:   Optional[str]
    issue_url:    Optional[str]
    issue_type:   Optional[str]
    priority:     Optional[str]
    summary:      Optional[str]
    dev_email:    Optional[str]
    email_status: Optional[str]
