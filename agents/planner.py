import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def create_plan(topic: str):
    prompt = f'''
You are a research planning agent.

Break the following topic into 5 detailed research tasks.

Topic:
{topic}

Return only bullet points.
'''

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a senior research planner."},
            {"role": "user", "content": prompt}
        ]
    )

    content = response.choices[0].message.content

    tasks = []

    for line in content.split("\n"):
        line = line.strip("- ").strip()
        if line:
            tasks.append(line)

    return tasks
