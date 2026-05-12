# Deep Research Agent

Multi-Agent autonomous research workflow built with FastAPI + OpenAI.

## Features

- Multi-Agent architecture
- Web search + scraping
- Autonomous planning
- Research summarization
- Markdown report generation
- FastAPI backend

## Setup

```bash
pip install -r requirements.txt
```

Create .env:

```env
OPENAI_API_KEY=your_key
```

Run:

```bash
uvicorn app:app --reload
```

## API

POST /research

```json
{
  "topic": "Future of AI Agents"
}
```
