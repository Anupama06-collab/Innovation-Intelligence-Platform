function InnovationMetrics({ result }) {

  if (!result) return null;

  return (

    <div>

      <h2>Innovation Metrics</h2>

      <div className="summary-grid">

        <div className="card">
          <h3>Market Potential</h3>
          <h2>
            {result.opportunity?.market_potential}%
          </h2>
        </div>

        <div className="card">
          <h3>Scalability</h3>
          <h2>
            {result.opportunity?.scalability}%
          </h2>
        </div>

        <div className="card">
          <h3>Investment Readiness</h3>
          <h2>
            {result.opportunity?.investment_readiness}%
          </h2>
        </div>

        <div className="card">
          <h3>Technology Readiness</h3>
          <h2>
            {result.startup_analysis?.technology_readiness}
          </h2>
        </div>

      </div>

    </div>

  );

}

export default InnovationMetrics;