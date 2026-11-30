import ollama, chromadb

def embed(text):
	return ollama.embed(model="nomic-embed-text", input=text)["embeddings"][0]

docs = [
	"SAP is an ERP software used by large companies to manage business processes.",
	"Purchase-to-pay covers ordering, receiving goods and paying the vendor.",
	"Python is popular for AI, automation and web development.",
	"Ollama lets you run open-source language models on your own laptop.",
	"Embeddings turn tet into numbers so we can search by meaning.",
]

client = chromadb.PersistentClient(path="db")
collection = client.get_or_create_collection("notes")
collection.upsert(
	ids=[str(i) for i in range(len(docs))],
	documents=docs,
	embeddings=[embed(d) for d in docs],
)

while True:
	question = input("\nAsk (or 'quit'): ")
	if question == "quit":
		break
	hits = collection.query(query_embeddings=[embed(question)], n_results=2)
	for doc in hits["documents"][0]:
		print("-", doc)