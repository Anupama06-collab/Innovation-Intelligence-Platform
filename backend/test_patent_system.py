from patent_retrieval_engine import retrieve_patents
from patent_faiss import rank_patents
from patent_risk_engine import calculate_patent_risk

idea = "AI crop disease prediction"

patents = retrieve_patents()

ranked_patents = rank_patents(
    idea,
    patents
)

risk = calculate_patent_risk(
    ranked_patents
)

print()

print("PATENT RISK")

print(risk)