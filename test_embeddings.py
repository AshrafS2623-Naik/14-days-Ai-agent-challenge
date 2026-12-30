
import numpy as np
from itertools import combinations

from langchain_huggingface import HuggingFaceEmbeddings


# Six example sentences
sentences = [
    # AI Agents topic
    "AI agents use tools to interact with their environment.",
    "An intelligent agent plans actions to achieve a specific goal.",
    "Language models can act as the reasoning engine of AI agents.",

    # Unrelated topics
    "Dogs need regular exercise and proper nutrition.",
    "Tax returns must be submitted before the filing deadline.",
    "Cricket teams use batting and bowling strategies to win matches."
]


# Load the local embedding model
print("Loading Hugging Face embedding model...")

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# Convert sentences into vectors
vectors = embeddings.embed_documents(sentences)

print("\nEmbedding results")
print("-----------------")
print("Total sentences:", len(sentences))
print("Vector dimensions:", len(vectors[0]))


# Cosine similarity calculation
def cosine_similarity(vector_a, vector_b):

    vector_a = np.array(vector_a)
    vector_b = np.array(vector_b)

    denominator = (
        np.linalg.norm(vector_a) *
        np.linalg.norm(vector_b)
    )

    if denominator == 0:
        return 0.0

    return float(
        np.dot(vector_a, vector_b) / denominator
    )


# Compare all unique pairs
print("\nALL PAIRWISE SIMILARITIES")
print("=" * 75)

for i, j in combinations(range(len(sentences)), 2):

    score = cosine_similarity(
        vectors[i],
        vectors[j]
    )

    if i < 3 and j < 3:
        category = "RELATED"
    else:
        category = "UNRELATED / MIXED"

    print(f"\nSentence {i + 1} vs Sentence {j + 1}")
    print(f"Similarity: {score:.4f}")
    print(f"Category: {category}")

    print("A:", sentences[i])
    print("B:", sentences[j])


print("\nTotal pair comparisons:", 15)
