# patent_landscape_engine.py

def generate_patent_landscape(
    patents
):

    domains = {}

    for patent in patents:

        domain = patent["domain"]

        domains[domain] = (

            domains.get(
                domain,
                0
            )

            + 1

        )

    return [

        {

            "name": domain,

            "value": count

        }

        for domain, count

        in domains.items()

    ]