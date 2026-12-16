
from pathlib import Path
import re

BASE_DIR = Path(__file__).resolve().parent.parent

KNOWLEDGE_BASE = BASE_DIR / "knowledge_base"


def search_documents(query):

    keywords = re.findall(r"\b\w+\b", query.lower())

    results = []

    for document in KNOWLEDGE_BASE.glob("*.md"):

        content = document.read_text(encoding="utf-8")

        content_lower = content.lower()

        score = sum(
            content_lower.count(keyword)
            for keyword in keywords
        )

        if score > 0:
            results.append({
                "title": document.stem,
                "filename": document.name,
                "content": content,
                "score": score
            })

    results.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    return results
