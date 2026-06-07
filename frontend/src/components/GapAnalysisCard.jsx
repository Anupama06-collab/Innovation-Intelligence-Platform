function GapAnalysisCard({ gap }) {

  if (!gap) return null;

  return (

    <div className="gap-card">

      <h2>
        Research-to-Patent Gap
      </h2>

      <div className="gap-metrics">

        <div className="metric-box">

          <h3>
            Research Strength
          </h3>

          <p>
            {gap.research_strength?.toFixed(2)}%
          </p>

        </div>

        <div className="metric-box">

          <h3>
            Patent Strength
          </h3>

          <p>
           {gap.patent_strength?.toFixed(2)}%
          </p>

        </div>

        <div className="metric-box">

          <h3>
            Gap Score
          </h3>

          <p>
            {gap.gap_score?.toFixed(2)}%
          </p>

        </div>

      </div>

      <div
        className={`opportunity-badge ${
          gap.opportunity_level.toLowerCase()
        }`}
      >

        Opportunity:
        {" "}
        {gap.opportunity_level}

      </div>

    </div>

  );

}

export default GapAnalysisCard;