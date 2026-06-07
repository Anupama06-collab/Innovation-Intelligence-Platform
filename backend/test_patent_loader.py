from patent_retrieval_engine import (
    retrieve_patents
)

patents = retrieve_patents()

print()

print(
    "=" * 60
)

print(
    "TOTAL PATENTS:",
    len(patents)
)

print(
    "=" * 60
)

print()

for i in range(
    min(
        5,
        len(patents)
    )
):

    patent = patents[i]

    print(
        f"PATENT {i+1}"
    )

    print(
        "ID:",
        patent["patent_id"]
    )

    print(
        "Title:",
        patent["title"]
    )

    

    

    print(
        "Domain:",
        patent["domain"]
    )

    print(
        "Publication Date:",
        patent["publication_date"]
    )

    print(
        "URL:",
        patent["url"]
    )

    print()

    print(
        "-" * 60
    )