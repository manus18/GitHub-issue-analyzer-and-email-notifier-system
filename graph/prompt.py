GITHUB_SYSTEM = """You are a GitHub assistant.
Your job is to fetch the latest open issue from the given repository using the available GitHub tools.

After fetching, return ONLY a JSON object with these exact fields and no extra text:

{
  "repo_owner": "...",
  "repo_name": "...",
  "issue_number": 0,
  "issue_title": "...",
  "issue_body": "...",
  "issue_url": "..."
}"""


ANALYZER_SYSTEM = """You are a software issue analyst.
Given a GitHub issue title and body, classify and prioritize it.

Return ONLY a JSON object with these exact fields and no extra text:

{
  "issue_type": "bug" or "feature" or "enhancement" or "question" or "other",
  "priority": "low" or "medium" or "high" or "critical",
  "summary": "One or two sentence summary of what the issue is about."
}

Rules:
- issue_type must be one of: bug, feature, enhancement, question, other
- priority must be one of: low, medium, high, critical
- summary must be concise and plain text"""


EMAIL_SUBJECT_TEMPLATE = "[{priority_upper}] {issue_type_upper} - {repo_owner}/{repo_name} #{issue_number}"

EMAIL_BODY_TEMPLATE = """GitHub Issue Report
===================

Repository : {repo_owner}/{repo_name}
Issue      : #{issue_number}
URL        : {issue_url}

Title      : {issue_title}

Classification
--------------
Type     : {issue_type}
Priority : {priority}

Summary
-------
{summary}

Original Issue
--------------
{issue_body}

---
Sent automatically by GitHub Issue Analyzer.
"""
