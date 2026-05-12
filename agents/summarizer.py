import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def summarize_findings(research_data):
    combined = ""

    for item in research_data:
        combined += f"\nTASK: {item['task']}\n"

        for finding in item["findings"]:
            combined += finding["content"] + "\n\n"

    prompt = f'''
Summarize the following research findings.

Focus on:
- Key insights
- Trends
- Important facts
- Risks
- Opportunities

Research:
{combined[:12000]}
'''

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are an expert research analyst."},
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content
