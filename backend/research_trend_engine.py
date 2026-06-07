def analyze_research_trends(
    papers
):

    if len(papers) == 0:

        return {}

    avg_year = round(

        sum(
            p["year"]
            for p in papers
        )

        /

        len(papers)

    )

    avg_citations = round(

        sum(
            p["citations"]
            for p in papers
        )

        /

        len(papers)

    )

    recent_papers = len(

        [

            p

            for p in papers

            if p["year"] >= 2023

        ]

    )

    recent_percent = round(

        recent_papers

        /

        len(papers)

        *

        100,

        2

    )

    activity = "LOW"

    if avg_citations > 100:

        activity = "HIGH"

    elif avg_citations > 30:

        activity = "MEDIUM"

    return {

        "average_year":
        avg_year,

        "average_citations":
        avg_citations,

        "recent_papers_percent":
        recent_percent,

        "research_activity":
        activity

    }