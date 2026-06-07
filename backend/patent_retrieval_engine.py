import pandas as pd


def load_excel_patents(
    file_path,
    domain
):

    try:

        df = pd.read_excel(
            file_path,
            header=1
        )

        df.columns = (
            df.columns
            .astype(str)
            .str.strip()
            .str.lower()
        )

        df = df.fillna("")

        patents = []

        for _, row in df.iterrows():

            patents.append({

                "patent_id":
                str(
                    row.get(
                        "id",
                        ""
                    )
                ),

                "title":
                str(
                    row.get(
                        "title",
                        ""
                    )
                ),

                
                

                "domain":
                domain,

                "priority_date":
                str(
                    row.get(
                        "priority date",
                        ""
                    )
                ),

                "filing_date":
                str(
                    row.get(
                        "filing/creation date",
                        ""
                    )
                ),

                "publication_date":
                str(
                    row.get(
                        "publication date",
                        ""
                    )
                ),

                "url":
                str(
                    row.get(
                        "result link",
                        ""
                    )
                ),

                "image":
                str(
                    row.get(
                        "representative figure link",
                        ""
                    )
                )

            })

        print(
            f"{domain}: {len(patents)} patents loaded"
        )

        return patents

    except Exception as e:

        print(
            f"\nERROR loading {file_path}"
        )

        print(e)

        return []


def retrieve_patents():

    patents = []

    patents += load_excel_patents(
        "../data/Agri_data/Agri_data.xlsx",
        "Agriculture"
    )

    patents += load_excel_patents(
        "../data/AI_data/AI_data.xlsx",
        "Artificial Intelligence"
    )

    patents += load_excel_patents(
        "../data/Cyber_data/Cyber_data.xlsx",
        "Cybersecurity"
    )

    patents += load_excel_patents(
        "../data/IoT_data/IoT_data.xlsx",
        "IoT"
    )

    patents += load_excel_patents(
        "../data/Block_data/Block_data.xlsx",
        "Blockchain"
    )

    patents += load_excel_patents(
        "../data/Health_data/Health_data.xlsx",
        "Healthcare"
    )

    return patents