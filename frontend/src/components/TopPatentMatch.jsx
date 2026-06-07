function TopPatentMatch({ patents }) {

  if (!patents || patents.length === 0)
    return null;

  const topPatent = patents[0];

  return (

    <div className="top-match-card">

      <h2>
        Top Patent Match
      </h2>

      <div className="top-match-content">

        <h3>
          {topPatent.title}
        </h3>

        <p>

          Similarity:

          {" "}

          {
            (
              topPatent.similarity * 100
            ).toFixed(1)
          }%

        </p>

        <p>

          Domain:

          {" "}

          {topPatent.domain}

        </p>

        <p>

          Publication:

          {" "}

          {topPatent.publication_date}

        </p>

        <a

          href={topPatent.url}

          target="_blank"

          rel="noreferrer"

        >

          Open Patent

        </a>

      </div>

    </div>

  );

}

export default TopPatentMatch;