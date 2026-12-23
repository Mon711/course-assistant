import argparse

from chunking import chunk_documents
from loader import load_documents
from retrieval import keyword_search


def main():
    parser = argparse.ArgumentParser(description="Search course material chunks.")
    parser.add_argument("query", nargs="?", default="vector embeddings")
    parser.add_argument("--folder", default="data/week5")
    parser.add_argument("--chunk-size", type=int, default=1000)
    parser.add_argument("--chunk-overlap", type=int, default=200)
    parser.add_argument("-k", type=int, default=3)
    args = parser.parse_args()

    if args.chunk_size <= 0 or not 0 <= args.chunk_overlap < args.chunk_size:
        parser.error("Require chunk size > overlap >= 0.")
    if args.k <= 0:
        parser.error("k must be positive.")

    documents = load_documents(args.folder)
    chunks = chunk_documents(documents, args.chunk_size, args.chunk_overlap)
    print(f"Loaded {len(documents)} documents; created {len(chunks)} chunks.")

    if not chunks:
        print("No searchable content. Check the folder and Markdown files.")
        return

    print(f"Query: {args.query!r}")
    results = keyword_search(args.query, chunks, k=args.k)
    matches = [result for result in results if result["score"] > 0]

    if not matches:
        print("No keyword matches.")
        return

    for result in matches:
        section = " > ".join(result["headings"].values()) or "(no heading)"
        print(f"\n--- {result['chunk_id']} | score: {result['score']} "
              f"| {len(result['text'])} characters ---")
        print(f"Section: {section}")
        print(result["text"])


if __name__ == "__main__":
    main()
