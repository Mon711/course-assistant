from pathlib import Path

def load_documents(folder_path):
    documents = []
    
    for md_file in sorted(Path(folder_path).glob("*.md")):
        documents.append({
            "source": md_file.name,
            "text": md_file.read_text(encoding="utf-8")
        })
    
    return documents
