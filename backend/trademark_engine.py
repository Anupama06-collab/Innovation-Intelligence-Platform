from rapidfuzz import fuzz

from trademark_dataset import (
    TRADEMARKS
)

def trademark_check(name):

    matches = []

    for trademark in TRADEMARKS:

        similarity = max(

    fuzz.partial_ratio(
        name.lower(),
        trademark.lower()
    ),

    fuzz.token_set_ratio(
        name.lower(),
        trademark.lower()
    )

)

        if similarity >= 40:

            matches.append({

                "name": trademark,

                "similarity": round(
                    similarity,
                    2
                )

            })

    matches.sort(

        key=lambda x:
        x["similarity"],

        reverse=True

    )

    highest = (
        matches[0]["similarity"]
        if matches
        else 0
    )

    if highest >= 85:

        risk = "HIGH"

    elif highest >= 65:

        risk = "MODERATE"

    else:

        risk = "LOW"

    return {

    "risk_level": risk,

    "highest_similarity": highest,

    "matches": matches[:5]

}