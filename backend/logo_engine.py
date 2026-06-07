import json
import faiss
import torch
import open_clip
import numpy as np

from PIL import Image

# -------------------
# Load CLIP
# -------------------

model, _, preprocess = open_clip.create_model_and_transforms(
    "ViT-B-32",
    pretrained="laion2b_s34b_b79k"
)

# -------------------
# Load Index
# -------------------

index = faiss.read_index(
    "../data/logo_index.faiss"
)

with open(
    "../data/logo_index_metadata.json",
    "r",
    encoding="utf-8"
) as f:

    metadata = json.load(f)

# -------------------
# Similarity Search
# -------------------

def check_logo_similarity(
    image_path
):

    image = preprocess(
        Image.open(
            image_path
        ).convert("RGB")
    ).unsqueeze(0)

    with torch.no_grad():

        feature = model.encode_image(
            image
        )

    feature = (
        feature /
        feature.norm(
            dim=-1,
            keepdim=True
        )
    )

    query = feature.cpu().numpy().astype(
        "float32"
    )

    scores, ids = index.search(
        query,
        5
    )

    results = []

    for score, idx in zip(
        scores[0],
        ids[0]
    ):

        results.append({

            "filename":
            metadata[idx]["filename"],

            "brand":
            metadata[idx]["brand"],

            "similarity":
            round(
                float(score) * 100,
                2
            )
        })

    top_score = float(
        scores[0][0]
    )

    if top_score > 0.80:

        risk = "HIGH"

    elif top_score > 0.60:

        risk = "MODERATE"

    else:

        risk = "LOW"

    return {

        "logo_risk":
        risk,

        "top_match":
        results[0],

        "similar_logos":
        results
    }