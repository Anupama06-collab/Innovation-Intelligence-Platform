import pickle
import numpy as np

from sentence_transformers import (
    SentenceTransformer
)

from patent_retrieval_engine import (
    retrieve_patents
)

model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)

print("Loading patents...")

patents = retrieve_patents()

print(
    f"{len(patents)} patents loaded"
)

texts = [

    patent["title"]

    for patent in patents

]

print(
    "Generating embeddings..."
)

embeddings = model.encode(
    texts,
    show_progress_bar=True
)

np.save(
    "cache/patent_embeddings.npy",
    embeddings
)

with open(
    "cache/patent_metadata.pkl",
    "wb"
) as f:

    pickle.dump(
        patents,
        f
    )

print(
    "Patent cache created successfully!"
)