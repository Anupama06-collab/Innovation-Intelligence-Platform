function TopResearchMatch({ papers }) {

  if (!papers || papers.length === 0)
    return null;

  const topPaper = papers[0];

  return (

    <div className="top-match-card">

      <h2>
        Top Research Match
      </h2>

      <div className="top-match-content">

        <h3>
          {topPaper.title}
        </h3>

        <p>

          Similarity:

          {" "}

          {
            (
              topPaper.similarity * 100
            ).toFixed(1)
          }%

        </p>

        <p>

          Research Score:

          {" "}

          {
            (
              topPaper.research_score * 100
            ).toFixed(1)
          }%

        </p>

        <p>

          Citations:

          {" "}

          {topPaper.citations}

        </p>

        <p>

          Year:

          {" "}

          {topPaper.year}

        </p>

        {

          topPaper.doi && (

            <a
              href={topPaper.doi}
              target="_blank"
              rel="noreferrer"
            >

              Open Paper

            </a>

          )

        }

      </div>

    </div>

  );

}

export default TopResearchMatch;