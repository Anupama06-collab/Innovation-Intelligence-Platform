def calculate_innovation_opportunity(

    research_strength,

    patent_strength,

    gap_score,

    novelty_score

):

    score = (

        0.30 * research_strength +

        0.30 * gap_score +

        0.20 * novelty_score +

        0.20 * (100 - patent_strength)

    )

    score = round(score, 2)

    if score >= 75:

        level = "HIGH"

    elif score >= 50:

        level = "MODERATE"

    else:

        level = "LOW"

    return {

        "innovation_opportunity_score":
        score,

        "opportunity_level":
        level

    }