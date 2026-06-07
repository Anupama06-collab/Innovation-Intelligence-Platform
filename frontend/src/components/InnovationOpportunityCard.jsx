function InnovationOpportunityCard({

  opportunity

}) {

  if (!opportunity)
    return null;

  return (

    <div className="opportunity-container">

      <h2>
        Innovation Opportunity
      </h2>

      <div className="opportunity-card">

        <h3>

          Opportunity Score

        </h3>

        <h1>

          {
            opportunity
            .innovation_opportunity_score
          }%

        </h1>

        <h2>

          {
            opportunity
            .opportunity_level
          }

        </h2>

      </div>

    </div>

  );

}

export default InnovationOpportunityCard;