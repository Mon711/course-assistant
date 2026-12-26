from langchain_text_splitters import MarkdownHeaderTextSplitter, RecursiveCharacterTextSplitter


def chunk_documents(documents):
    headings = MarkdownHeaderTextSplitter(
        headers_to_split_on=[("#", "heading"), ("##", "subheading")],
        strip_headers=False,
    )
    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=150)
    chunks = []

    for document in documents:
        sections = headings.split_text(document["text"])
        for chunk in splitter.split_documents(sections):
            chunks.append({
                "source": document["source"],
                "heading": chunk.metadata.get("heading", ""),
                "subheading": chunk.metadata.get("subheading", ""),
                "chunk_id": len(chunks) + 1,
                "text": chunk.page_content,
            })
            
    return chunks
