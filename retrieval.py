def keyword_search(query, documents, k=3):
    keywords = query.lower().split()
    scored_documents = []

    for document in documents:
        result = {**document, "score": 0}
        scored_documents.append(result)

    for keyword in keywords:
        for document in scored_documents:
            if keyword in document["text"].lower():
                document["score"] += document["text"].lower().count(keyword)

    sorted_docs = sorted(scored_documents, key=lambda d: d["score"], reverse=True)

    return sorted_docs[:k]
