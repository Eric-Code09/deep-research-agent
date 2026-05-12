from tools.search import search_web
from tools.scraper import scrape_page

def research_topic(task: str):
    search_results = search_web(task)

    findings = []

    for result in search_results[:3]:
        url = result["href"]

        try:
            content = scrape_page(url)

            findings.append({
                "title": result["title"],
                "url": url,
                "content": content[:3000]
            })

        except Exception as e:
            print(e)

    return {
        "task": task,
        "findings": findings
    }
