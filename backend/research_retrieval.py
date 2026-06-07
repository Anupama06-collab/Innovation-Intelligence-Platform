import requests


def search_papers(query):

    url = (
        "https://api.openalex.org/works"
        f"?search={query}"
        "&per-page=10"
    )

    response = requests.get(url)

    data = response.json()

    papers = []

    for work in data["results"]:

        papers.append({

            "title":
            work.get(
                "title",
                ""
            ),

            "year":
            work.get(
                "publication_year",
                ""
            ),

            "citations":
            work.get(
                "cited_by_count",
                0
            ),

            "doi":
            work.get(
                "doi",
                ""
            ),

            "paper_url":
            work.get(
                "id",
                ""
            )

        })

    return papers