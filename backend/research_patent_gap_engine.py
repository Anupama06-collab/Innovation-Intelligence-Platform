def calculate_research_patent_gap(

    research_papers,
    patents

):

    if not research_papers:

        return {

            "research_strength": 0,
            "patent_strength": 0,
            "gap_score": 0,
            "opportunity_level": "LOW"

        }

    if not patents:

        return {

            "research_strength": 0,
            "patent_strength": 0,
            "gap_score": 0,
            "opportunity_level": "LOW"

        }

    research_strength = (

        sum(

            paper["similarity"]

            for paper in research_papers

        )

        /

        len(research_papers)

        * 100

    )

    patent_strength = (

        sum(

            patent["similarity"]

            for patent in patents[:10]

        )

        /

        min(

            len(patents),
            10

        )

        * 100

    )

    gap_score = (

        research_strength

        -

        patent_strength

    )

    research_strength = round(
        float(research_strength),
        2
    )

    patent_strength = round(
        float(patent_strength),
        2
    )

    gap_score = round(
        float(gap_score),
        2
    )

    if gap_score >= 20:

        opportunity = "HIGH"

    elif gap_score >= 10:

        opportunity = "MEDIUM"

    else:

        opportunity = "LOW"

    return {

        "research_strength":
        research_strength,

        "patent_strength":
        patent_strength,

        "gap_score":
        gap_score,

        "opportunity_level":
        opportunity

    }