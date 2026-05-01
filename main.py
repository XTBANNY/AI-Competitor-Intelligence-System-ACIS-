
from agents.scraper import scrape_website
from agents.structurer import structure_content
from agents.reasoner import run_reasoning
from memory.vector_store import add_memory, search_memory
from config import TARGETS

def run():
    for t in TARGETS:
        raw = scrape_website(t["url"])
        structured = structure_content("\n".join(raw))

        history = search_memory(structured)

        combined = f"""
History:
{history}

Current:
{structured}
"""

        result = run_reasoning(combined)

        add_memory(structured)

        print("\n=== AI Competitor Intelligence Report ===\n")
        print(result)

if __name__ == "__main__":
    run()
