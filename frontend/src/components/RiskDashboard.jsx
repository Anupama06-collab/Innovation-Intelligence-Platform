function RiskDashboard({ result }) {

  if (!result)
    return null;

  return (

    <div>

      <h2>
        Intellectual Property Risk Dashboard
      </h2>

      <div className="summary-grid">

        <div className="risk-card low">

          <h3>
            Patent Risk
          </h3>

          <h2>
            {
              result.risk_analysis
                ?.risk_level
            }
          </h2>

        </div>

        <div className="risk-card low">

          <h3>
            Research Risk
          </h3>

          <h2>
            LOW
          </h2>

        </div>

        <div className="risk-card moderate">

          <h3>
            Trademark Risk
          </h3>

         <h2>
  {
    result?.trademark_analysis
      ?.risk_level || "LOW"
  }
</h2>

        </div>

        

      </div>

    </div>

  );

}

export default RiskDashboard;