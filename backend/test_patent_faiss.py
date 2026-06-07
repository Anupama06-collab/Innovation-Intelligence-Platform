from patent_retrieval_engine import (
    retrieve_patents
)

from patent_faiss import (
    rank_patents
)

idea = (
    "AI crop disease prediction"
)

patents = retrieve_patents()

results = rank_patents(
    idea,
    patents
)

print()

print(
    "TOP PATENT MATCHES"
)

print()

for patent in results:

    print(
        patent["title"]
    )

    print(
        "Similarity:",
        patent["similarity"]
    )

    print(
        "Domain:",
        patent["domain"]
    )

    print(
        "URL:",
        patent["url"]
    )

    print()