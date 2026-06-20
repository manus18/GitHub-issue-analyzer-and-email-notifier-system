# GitHub Issue Analyzer & Email Notifier

This repository implements a pipeline that fetches GitHub issues, analyzes them for type/priority/summary, and sends email notifications to developers.

Overview
- Fetch open issues from a GitHub repository
- Classify and prioritize issues using an LLM-based analyzer
- Generate concise summaries for developers
- Send notifications via an email service

Quickstart

1. Install dependencies:

```powershell
pip install -r requirements.txt
```

2. Configure environment variables in a `.env` file (see `read.md` for example).

3. Run CLI example:

```powershell
python main.py
```

4. Run Streamlit UI:

```powershell
streamlit run app.py
```

Repository layout

- `main.py` — CLI entrypoint
- `app.py` — Streamlit UI
- `agents/` — agent implementations (`github_agent`, `analyzer_agent`, `email_agent`)
- `graph/` — pipeline orchestration, prompts, and state
- `tools/mcp_client.py` — MCP client setup

Contributing

Ensure API keys and endpoints are set before running. When updating prompts or agent logic, add tests or manual run notes.
