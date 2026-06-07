from research_retrieval import search_papers

papers = search_papers(
    "AI crop disease prediction"
)

for paper in papers[:3]:

    print(
        paper["title"]
    )

    print(
        paper["year"]
    )

    print(
        paper["citations"]
    )

    print(
        paper["doi"]
    )

    print()