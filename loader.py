from pathlib import Path

def load_documents(folder_path):
    documents = []
    
    for md_file in Path(folder_path).glob("*.md"):
        documents.append({
            "source": md_file.name,
            "text": md_file.read_text(encoding="utf-8")
        })
        
        return documents
    

documents = load_documents("data/week5")
print("Documents loaded:", len(documents))
print("First source:", documents[0]["source"])
print("First 200 characters:", documents[0]["text"][:200])