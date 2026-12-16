
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

KNOWLEDGE_BASE = BASE_DIR / "knowledge_base"


def list_documents():

    documents = list(KNOWLEDGE_BASE.glob("*.md"))

    print("Available Knowledge Base Documents:\n")

    for index, document in enumerate(documents, start=1):
        print(f"{index}. {document.name}")


if __name__ == "__main__":
    list_documents()
