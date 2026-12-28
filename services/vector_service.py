import chromadb
from uuid import uuid4

# Create persistent ChromaDB client
client = chromadb.PersistentClient(
    path="./data/chroma_db"
)

# Create or connect to collection
collection = client.get_or_create_collection(
    name="documents"
)


def store_chunks(chunks, embeddings, document_id):

    # Remove old chunks belonging to this document
    existing = collection.get(
        where={"document_id": document_id}
    )

    if existing["ids"]:
        collection.delete(ids=existing["ids"])

    # Generate unique IDs
    ids = [str(uuid4()) for _ in chunks]

    # Convert embeddings to Python lists
    embedding_list = embeddings.tolist()

    # Store everything in one batch
    collection.add(
        ids=ids,
        documents=chunks,
        embeddings=embedding_list,
        metadatas=[
            {"document_id": document_id}
            for _ in chunks
        ]
    )


def search_similar_chunks(query_embedding, document_id, top_k=3):

    # Check whether this document has stored chunks
    document_data = collection.get(
        where={"document_id": document_id}
    )

    if not document_data["ids"]:
        return []

    results = collection.query(
        query_embeddings=[query_embedding.tolist()],
        n_results=min(top_k, len(document_data["ids"])),
        where={"document_id": document_id}
    )

    return results["documents"][0]