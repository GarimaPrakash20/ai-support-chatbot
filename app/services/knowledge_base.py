import faiss
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

documents = []
index = None


def build_index(docs):

    global index
    global documents

    documents = docs

    embeddings = model.encode(docs)

    dimension = len(embeddings[0])

    index = faiss.IndexFlatL2(dimension)
    index.add(embeddings)


def search_docs(query, k=3):

    query_vector = model.encode([query])

    distances, indices = index.search(query_vector, k)

    results = []

    for i in indices[0]:
        results.append(documents[i])

    return results
