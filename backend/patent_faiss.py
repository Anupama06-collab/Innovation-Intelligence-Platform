import faiss
import numpy as np

from sentence_transformers import (
    SentenceTransformer
)
model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)
def rank_patents(
    idea,
    patents
):
    patent_texts = [
        patent["title"]
        for patent in patents
    ]
    patent_embeddings = model.encode(
        patent_texts,
        show_progress_bar=True
    )

    patent_embeddings = np.array(
        patent_embeddings
    ).astype(
        "float32"
    )
    faiss.normalize_L2(
        patent_embeddings
    )
    dimension = patent_embeddings.shape[1]

    index = faiss.IndexFlatIP(
        dimension
    )

    index.add(
        patent_embeddings
    )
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
        10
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