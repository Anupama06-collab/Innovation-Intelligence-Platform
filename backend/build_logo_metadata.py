import json

annotation_file = r"../data/flickr_logos_27_dataset/flickr_logos_27_dataset_training_set_annotation.txt"

metadata = []

with open(
    annotation_file,
    "r",
    encoding="utf-8"
) as f:

    for line in f:

        parts = line.strip().split()

        if len(parts) >= 2:

            metadata.append({

                "filename": parts[0],

                "brand": parts[1]

            })

with open(
    "../data/logo_metadata.json",
    "w",
    encoding="utf-8"
) as f:

    json.dump(
        metadata,
        f,
        indent=4
    )

print(
    f"Saved {len(metadata)} entries"
)