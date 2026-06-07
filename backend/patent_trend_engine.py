from collections import defaultdict


def generate_patent_trend(
    patents
):

    yearly_counts = defaultdict(int)

    for patent in patents:

        date = patent.get(
            "publication_date",
            ""
        )

        if date:

            year = str(date)[:4]

            if year.isdigit():

                yearly_counts[year] += 1

    trend = []

    for year in sorted(
        yearly_counts.keys()
    ):

        trend.append({

            "year": year,

            "count":
            yearly_counts[year]

        })

    return trend