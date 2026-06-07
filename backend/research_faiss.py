import faiss
import numpy as np

from sentence_transformers import (
    SentenceTransformer
)

model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)


def rank_papers(
    idea,
    papers
):

    if len(papers) == 0:

        return []

    paper_texts = []

    for paper in papers:

        text = paper["title"]

        paper_texts.append(
            text
        )

    paper_embeddings = model.encode(
        paper_texts
    )

    paper_embeddings = np.array(
        paper_embeddings
    ).astype("float32")

    dimension = (
        paper_embeddings.shape[1]
    )

    index = faiss.IndexFlatL2(
        dimension
    )

    index.add(
        paper_embeddings
    )

    query_embedding = model.encode(
        [idea]
    )

    query_embedding = np.array(
        query_embedding
    ).astype("float32")

    distances, indices = index.search(

        query_embedding,

        len(papers)

    )

    ranked_papers = []

    max_distance = max(
        distances[0]
    ) + 1e-6

    for rank, idx in enumerate(
        indices[0]
    ):

        paper = papers[idx]

        similarity = (

            1
            -
            (
                distances[0][rank]
                /
                max_distance
            )

        )

        paper["similarity"] = round(
            similarity,
            3
        )

        ranked_papers.append(
            paper
        )

    return ranked_papers