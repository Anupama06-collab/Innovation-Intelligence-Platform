def calculate_patent_risk(
    patents
):

    top_similarity = patents[0][
        "similarity"
    ]

    risk_score = round(
        top_similarity * 100,
        2
    )

    if top_similarity >= 0.75:

        level = "HIGH"

    elif top_similarity >= 0.55:

        level = "MEDIUM"

    else:

        level = "LOW"

    return {

        "risk_score":
        risk_score,

        "risk_level":
        level

    }