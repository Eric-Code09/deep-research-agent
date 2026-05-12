from fastapi import FastAPI
from pydantic import BaseModel

from agents.planner import create_plan
from agents.researcher import research_topic
from agents.summarizer import summarize_findings
from agents.writer import write_report

app = FastAPI()

class ResearchRequest(BaseModel):
    topic: str

@app.post("/research")
def research(req: ResearchRequest):
    topic = req.topic

    plan = create_plan(topic)

    all_research = []

    for step in plan:
        result = research_topic(step)
        all_research.append(result)

    summary = summarize_findings(all_research)

    report = write_report(topic, summary)

    return {
        "topic": topic,
        "plan": plan,
        "summary": summary,
        "report": report
    }
