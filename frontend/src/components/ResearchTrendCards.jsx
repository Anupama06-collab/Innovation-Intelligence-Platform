function ResearchTrendCards({ trends }) {

  if (!trends) return null;

  return (

    <div>

      <h2>
        Research Trends
      </h2>

      <div className="summary-grid">

        <div className="card">

          <h3>
            Research Activity
          </h3>

          <h2>
            {trends.research_activity}
          </h2>

        </div>

        <div className="card">

          <h3>
            Average Citations
          </h3>

          <h2>
            {trends.average_citations}
          </h2>

        </div>

        <div className="card">

          <h3>
            Average Year
          </h3>

          <h2>
            {trends.average_year}
          </h2>

        </div>

        <div className="card">

          <h3>
            Recent Papers
          </h3>

          <h2>
            {trends.recent_papers_percent}%
          </h2>

        </div>

      </div>

    </div>

  );

}

export default ResearchTrendCards;