import os
import json
import faiss
import torch
import numpy as np
import open_clip

from PIL import Image

# -------------------
# Load CLIP
# -------------------

model, _, preprocess = open_clip.create_model_and_transforms(
    "ViT-B-32",
    pretrained="laion2b_s34b_b79k"
)

# -------------------
# Paths
# -------------------

IMAGE_FOLDER = r"../data/flickr_logos_27_dataset/flickr_logos_27_dataset_images"

with open(
    "../data/logo_metadata.json",
    "r",
    encoding="utf-8"
) as f:

    metadata = json.load(f)

# -------------------
# Create Embeddings
# -------------------

embeddings = []
valid_metadata = []

for i, item in enumerate(metadata):

    image_path = os.path.join(
        IMAGE_FOLDER,
        item["filename"]
    )

    if not os.path.exists(image_path):
        continue

    try:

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

        embeddings.append(
            feature.cpu().numpy()[0]
        )

        valid_metadata.append(
            item
        )

        if i % 100 == 0:

            print(
                f"Processed {i}"
            )

    except Exception as e:

        print(
            f"Error: {image_path}"
        )

# -------------------
# Convert
# -------------------

embeddings = np.array(
    embeddings
).astype(
    "float32"
)

# Check if embeddings were created
if embeddings.shape[0] == 0:
    print("Error: No embeddings were created. Check if images exist in the folder.")
    exit(1)

# -------------------
# FAISS Index
# -------------------

index = faiss.IndexFlatIP(
    embeddings.shape[1]
)

index.add(
    embeddings
)

faiss.write_index(
    index,
    "../data/logo_index.faiss"
)

# -------------------
# Save Metadata
# -------------------

with open(
    "../data/logo_index_metadata.json",
    "w",
    encoding="utf-8"
) as f:

    json.dump(
        valid_metadata,
        f,
        indent=4
    )

print(
    "Logo Index Created Successfully"
)

print(
    f"Total Logos: {len(valid_metadata)}"
)