
from studybuddy.loaders import load_all
from studybuddy.kb import split_docs, get_embeddings


# Load documents
documents = load_all("data")

# Split documents
chunks = split_docs(documents)

print("Original documents:", len(documents))
print("Generated chunks:", len(chunks))

print("\nFirst chunk:")
print(chunks[0].page_content[:300])

print("\nChunk metadata:")
print(chunks[0].metadata)


# Generate an embedding
embedding_model = get_embeddings()

vector = embedding_model.embed_query(
    "How do AI agents use tools?"
)

print("\nEmbedding results")
print("Vector dimensions:", len(vector))
print("First 10 values:", vector[:10])
