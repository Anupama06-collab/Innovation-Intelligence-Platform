def calculate_research_scores(papers):

    if len(papers) == 0:
        return papers

    max_citations = max(
        paper["citations"]
        for paper in papers
    )

    if max_citations == 0:
        max_citations = 1

    for paper in papers:

        citation_score = (
            paper["citations"]
            /
            max_citations
        )

        research_score = (

            0.7 *
            paper["similarity"]

            +

            0.3 *
            citation_score

        )

        paper[
            "research_score"
        ] = round(
            research_score,
            3
        )

    papers.sort(

        key=lambda x:
        x["research_score"],

        reverse=True

    )

    return papers