import requests
import json

url = "https://search.patentsview.org/api/v1/patent/"

query = {
    "q": {
        "_text_any": {
            "patent_title": [
                "artificial intelligence",
                "machine learning",
                "deep learning",
                "neural network",
                "computer vision"
            ]
        }
    },
    "f": [
        "patent_id",
        "patent_title",
        "patent_abstract",
        "patent_date"
    ],
    "o": {
        "size": 100
    }
}

response = requests.post(
    url,
    json=query
)

data = response.json()

patents = []

for patent in data.get("patents", []):

    patent_id = patent.get("patent_id", "")

    patents.append({
        "patent_id": patent_id,
        "title": patent.get(
            "patent_title", ""
        ),
        "abstract": patent.get(
            "patent_abstract", ""
        ),
        "domain": "AI",
        "date": patent.get(
            "patent_date", ""
        ),
        "url":
        f"https://patents.google.com/patent/{patent_id}"
    })

with open(
    "data/patents/ai_patents.json",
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
    f"{len(patents)} patents saved"
)