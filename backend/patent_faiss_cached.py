import faiss
import pickle
import numpy as np

from sentence_transformers import (
    SentenceTransformer
)

model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)

print(
    "Loading patent cache..."
)

embeddings = np.load(
    "cache/patent_embeddings.npy"
)

with open(
    "cache/patent_metadata.pkl",
    "rb"
) as f:

    patents = pickle.load(
        f
    )

embeddings = embeddings.astype(
    "float32"
)

faiss.normalize_L2(
    embeddings
)

dimension = embeddings.shape[1]

index = faiss.IndexFlatIP(
    dimension
)

index.add(
    embeddings
)

def rank_patents(
    idea,
    top_k=10
):

    query_embedding = model.encode(
        [idea]
    )

    query_embedding = np.array(
        query_embedding
    ).astype(
        "float32"
    )

    faiss.normalize_L2(
        query_embedding
    )

    similarities, indices = index.search(
        query_embedding,
        top_k
    )

    results = []

    for sim, idx in zip(

        similarities[0],

        indices[0]

    ):

        patent = patents[idx].copy()

        patent["similarity"] = round(
            float(sim),
            3
        )

        results.append(
            patent
        )

    return results