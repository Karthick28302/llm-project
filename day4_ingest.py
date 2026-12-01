import ollama, chromadb, glob, os

def embed(text):
    return ollama.embed(model="nomic-embed-text", input="search_document: " + text)["embeddings"][0]

def chunk_text(text, size=500, overlap=100):
    chunks, start = [], 0
    while start < len(text):
        chunks.append(text[start:start + size])
        start += size - overlap
    return chunks

client = chromadb.PersistentClient(path="db")
try:
    client.delete_collection("rag")
except Exception:
    pass
collection = client.create_collection("rag", metadata={"hnsw:space": "cosine"})

for path in glob.glob("docs/*.txt"):
    name = os.path.basename(path)
    text = open(path, encoding="utf-8").read()
    for i, chunk in enumerate(chunk_text(text)):
        collection.add(
            ids=[f"{name}-{i}"],
            documents=[chunk],
            embeddings=[embed(chunk)],
            metadatas=[{"source": name}],
        )
    print("Ingested", name)

print("Total chunks:", collection.count())