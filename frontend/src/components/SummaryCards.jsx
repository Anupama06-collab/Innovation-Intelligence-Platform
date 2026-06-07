function SummaryCards({ result }) {

  if (!result) return null;

  return (

    <div className="summary-grid">

      <div className="card">
        <h3>Startup Score</h3>
        <h2>
          {result.opportunity?.startup_score}%
        </h2>
      </div>

      <div className="card">
        <h3>Novelty Score</h3>
        <h2>
          {result.novelty?.novelty_score}%
        </h2>
      </div>

      <div className="card">
        <h3>Risk Level</h3>
        <h2>
          {result.risk_analysis?.risk_level}
        </h2>
      </div>

      <div className="card">
        <h3>Success Probability</h3>
        <h2>
          {result.success_prediction?.success_probability}%
        </h2>
      </div>

    </div>

  );
}

export default SummaryCards;