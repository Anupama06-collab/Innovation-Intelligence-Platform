function ResearchCards({ papers }) {

  if (!papers || papers.length === 0) {
    return (
      <div>
        <h2>Research Intelligence</h2>
        <p>No research papers found</p>
      </div>
    );
  }

  return (
    <div>

      <h2>Research Intelligence</h2>

      <div className="cards-container">

        {papers.map((paper, index) => (

          <div
            key={index}
            className="card paper-card"
          >

            <h3>{paper.title}</h3>

            <p>
              <strong>Year:</strong> {paper.year}
            </p>

            <p>
              <strong>Citations:</strong> {paper.citations}
            </p>
            <p>
  Similarity:
  {(paper.similarity * 100)
      .toFixed(1)}%
</p>

            {paper.doi && (
              <a
                href={paper.doi}
                target="_blank"
                rel="noreferrer"
              >
                📄 Open Paper
              </a>
            )}

            <br />
            <br />

            {paper.paper_url && (
              <a
                href={paper.paper_url}
                target="_blank"
                rel="noreferrer"
              >
                🔗 View on OpenAlex
              </a>
            )}

          </div>

        ))}

      </div>

    </div>
  );
}

export default ResearchCards;