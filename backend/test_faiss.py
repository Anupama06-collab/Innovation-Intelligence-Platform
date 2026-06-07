from research_retrieval import (
    search_papers
)

from research_faiss import (
    rank_papers
)

idea = (
    "AI crop disease prediction"
)

papers = search_papers(
    idea
)

ranked = rank_papers(
    idea,
    papers
)

for paper in ranked:

    print(
        paper["title"]
    )

    print(
        paper["similarity"]
    )

    print()