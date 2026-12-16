
from retriever import search_documents


if __name__ == "__main__":

    query = input("Ask your question: ")

    results = search_documents(query)

    if not results:
        print("\nNo matching documents found.")

    else:
        print("\nRelevant Documents:\n")

        for result in results:

            print(f"Document: {result['filename']}")
            print(f"Relevance Score: {result['score']}")
            print("\nContent:")
            print(result["content"])
            print("-" * 50)
