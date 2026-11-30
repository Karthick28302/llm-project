import ollama, math

def embed(text):
	return ollama.embed(model="nomic-embed-text", input=text)["embeddings"][0]

def cosine(a,b):
	dot = sum(x * y for x, y in zip(a, b))
	return dot / (math.sqrt(sum(x * x for x in a)) * math.sqrt(sum(y * y for y in b)))

base = embed("How do I learn Python programming?")
for sentence in [
	"Best way to study Python coding",
	"Tips for becoming a Python Developer",
	"My favourite food is dosa",
]:
	print(round(cosine(base, embed(sentence)), 3), "-", sentence)