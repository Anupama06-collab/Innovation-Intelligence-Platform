from datasets import load_dataset
import json

from datasets import load_dataset

dataset = load_dataset(
    "HUPD/hupd"
)

print(dataset)

print("Loading dataset...")

dataset = load_dataset(
    "HUPD/hupd",
    "sample",
    split="train",
    trust_remote_code=True
)

patents = []

for item in dataset.select(
    range(min(1000, len(dataset)))
):

    patents.append({

        "title":
        str(item.get(
            "title",
            ""
        )),

        "abstract":
        str(item.get(
            "abstract",
            ""
        )),

        "domain":
        str(item.get(
            "ipc_label",
            "Unknown"
        ))

    })

with open(
    "../data/patents.json",
    "w",
    encoding="utf-8"
) as f:

    json.dump(
        patents,
        f,
        indent=4,
        ensure_ascii=False
    )

print(
    f"Saved {len(patents)} patents"
)

