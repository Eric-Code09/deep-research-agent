import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def write_report(topic: str, summary: str):
    prompt = f'''
Write a professional research report.

Topic:
{topic}

Summary:
{summary}

The report should contain:
- Executive Summary
- Market Overview
- Key Insights
- Challenges
- Future Trends
- Final Conclusion

Format in Markdown.
'''

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a world-class report writer."},
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content
