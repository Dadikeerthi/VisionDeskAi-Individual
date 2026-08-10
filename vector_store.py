import chromadb
from sentence_transformers import SentenceTransformer

client = chromadb.PersistentClient(path="chroma_db")

collection = client.get_or_create_collection(
    name="visiondesk_documents"
)

embedding_model = SentenceTransformer("all-MiniLM-L6-v2")


def store_embeddings(chunks, embeddings):

    ids = []

    for i in range(len(chunks)):
        ids.append(f"chunk_{i}")

    existing = collection.count()

    collection.add(
        ids=[f"chunk_{existing+i}" for i in range(len(chunks))],
        documents=chunks,
        embeddings=embeddings.tolist()
    )


def search_documents(question):

    query_embedding = embedding_model.encode(question)

    results = collection.query(
        query_embeddings=[query_embedding.tolist()],
        n_results=3
    )

    return results