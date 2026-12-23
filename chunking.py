from langchain_text_splitters import (
    MarkdownHeaderTextSplitter,
    RecursiveCharacterTextSplitter,
)


def chunk_documents(documents, chunk_size=1000, chunk_overlap=200):
    """Split Markdown into sections, then split large sections into chunks."""
    headers = [("#" * level, f"h{level}") for level in range(1, 7)]
    section_splitter = MarkdownHeaderTextSplitter(
        headers_to_split_on=headers,
        strip_headers=True,
    )
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        length_function=len,
    )

    chunks = []
    for document in documents:
        sections = section_splitter.split_text(document["text"])
        for index, part in enumerate(text_splitter.split_documents(sections), start=1):
            chunks.append({
                "source": document["source"],
                "chunk_id": f'{document["source"]}#{index}',
                "headings": dict(part.metadata),
                "text": part.page_content,
            })

    return chunks
