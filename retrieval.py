def keyword_search(query, documents, k=3):
    keywords = query.split()
    if len(keywords) > 3:
        keywords = keywords[:3]

    for document in documents:
        document["score"] = 0

    for keyword in keywords:
        for document in documents:
            if keyword in document["text"]:
                document["score"] += 1

    sorted_docs = sorted(documents, key=lambda d: d["score"], reverse=True)

    return sorted_docs
