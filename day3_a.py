import ollama

result = ollama.embed(model="nomic-embed-text", input="Python is a programming language")
vector = result["embeddings"][0]

print("Length:", len(vector))
print("First 5 numbers:", vector[:5])