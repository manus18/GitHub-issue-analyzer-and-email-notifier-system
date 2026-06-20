# GitHub Issue Analyzer & Email Notifier

A lightweight pipeline that fetches GitHub issues, analyzes them (type/priority/summary), and sends email notifications to developers.

## Features
- Fetch latest open issues from a repository
- Analyze issue content and classify type and priority
- Generate short summaries for developers
- Send formatted email notifications

## Quick Start

Prerequisites:
- Python 3.10+
- Environment variables configured (see `.env` example)

Install dependencies:

```powershell
pip install -r requirements.txt
```

Run CLI (quick test):

```powershell
python main.py
```

Run Streamlit UI:

```powershell
streamlit run app.py
```

## Configuration
Create a `.env` file with the following variables:

```
GITHUB_TOKEN=<your_github_token>
COMPOSIO_API_KEY=<your_composio_api_key>
COMPOSIO_URL=<composio_endpoint>
AWS_REGION=<aws_region>
AWS_ACCESS_KEY_ID=<your_aws_key>
AWS_SECRET_ACCESS_KEY=<your_aws_secret>
```

## Project Layout

- `main.py` — CLI entry point
- `app.py` — Streamlit UI
- `agents/` — three agents: GitHub fetcher, analyzer, email sender
- `graph/` — pipeline orchestration and prompts
- `tools/mcp_client.py` — MCP client configuration

## Notes
- This repository uses async agents and integrates with Model Context Protocol (MCP) and external LLMs. Ensure API keys and endpoints are valid before running.

---
Generated and added by local workspace automation.
