function ExecutiveSummaryCard({

  summary

}) {

  if (!summary)
    return null;

  return (

    <div className="summary-card">

      <h2>

        Executive Summary

      </h2>

      <p>

        {summary}

      </p>

    </div>

  );

}

export default ExecutiveSummaryCard;