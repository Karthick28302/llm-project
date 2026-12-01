import ollama, chromadb

THRESHOLD = 0.6  # lower = stricter; tune this

def embed_query(text):
	return ollama.embed(model="nomic-embed-text", input="search_query: " + text)["embeddings"][0]

collection = chromadb.PersistentClient(path="db").get_collection("rag")

while True:
	question = input("\nAsk (or 'quit'): ")
	if question == "quit":
		break

	res = collection.query(query_embeddings=[embed_query(question)], n_results=3)
	docs = res["documents"][0]
	metas = res["metadatas"][0]
	dists = res["distances"][0]
	print("Distances:", [round(d, 2) for d in dists])

	good = [(d, m) for d, m, dist in zip(docs, metas, dists) if dist < THRESHOLD]
	if not good:
		print("I don't know. That isn't in my documents.")
		continue

	context = "\n\n".join(d for d, _ in good)
	prompt = (
		"Anser using ONLY the context below. If the answer is not in the context, "
		"Say \"I don't know\".\n\n"
		f"Context:\n{context}\n\nQuestion: {question}"
	)

	print("\nAnswer: ", end="", flush=True)
	for chunk in ollama.chat(
		model="llama3.2",
		messages=[{"role": "user", "content": prompt}],
		stream=True,
		options={"temperature": 0},
	):
		print(chunk["message"]["content"], end="", flush=True)

	print("\n\nSources:", sorted({m["source"] for _, m in good}))