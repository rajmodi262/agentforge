# AgentForge

Type a startup idea and watch seven AI agents write the plan and argue about it.

![AgentForge start page](docs/images/start.png)

Four agents work at the same time. The others build on their answers. At the end they hold a short debate, and a report is compiled as a PDF. You can follow each step live in the browser.

## What I learned

A later test compared the seven agents with one strong prompt. The result was a tie. So more agents did not mean a better plan. That finding led to [Phantom Hunter](https://github.com/rajmodi262/phantom-hunter), where agents check facts in real documents.

## Run it

```bash
git clone https://github.com/rajmodi262/agentforge.git
cd agentforge
cp .env.example .env
docker compose up
```

`MOCK_MODE=true` runs the app without an API key. For real answers, add a Claude or Gemini key to `.env`.

## Tests

```bash
cd backend && pytest
cd frontend && npm test
```

78 backend tests pass, with 2 live-service tests skipped. 10 frontend tests pass.

## Built with

Python, FastAPI, LangGraph, WebSockets, PostgreSQL, Redis, React, TypeScript, Docker.

## Data model

```mermaid
erDiagram
  users ||--o{ projects : has
  projects ||--o{ workflow_runs : has
  workflow_runs ||--o{ agent_tasks : has
  workflow_runs ||--o{ agent_messages : has
  workflow_runs ||--o{ agent_logs : has
  projects ||--o{ project_reports : has
  users {
    guid id
    string email
    string name
    string role
  }
  projects {
    guid id
    guid user_id
    string title
    text business_idea
    string target_market
  }
  workflow_runs {
    guid id
    guid project_id
    string status
    datetime started_at
    datetime completed_at
  }
  agent_tasks {
    guid id
    guid workflow_id
    string agent_name
    string status
    json input_context
  }
  agent_messages {
    guid id
    guid workflow_id
    string sender
    string recipient
    string message_type
  }
  agent_logs {
    guid id
    guid workflow_id
    string agent_name
    integer prompt_tokens
    integer completion_tokens
  }
  project_reports {
    guid id
    guid project_id
    string file_path
    integer file_size
    datetime generated_at
  }
  prompt_versions {
    guid id
    string agent_name
    integer version
    text system_prompt
    json output_schema
  }
```

## Limits

- The plans are written by a language model. Market sizes and costs in them are not checked.
- The project is no longer developed. Phantom Hunter replaced it.

Licence: [MIT](LICENSE)
