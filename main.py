from loader import load_documents
from retrieval import keyword_search


def main():
    documents = load_documents("data/week5")

    results = keyword_search("vector embeddings", documents)

    for result in results:
        print(result["source"], result["score"])


if __name__ == "__main__":
    main()
