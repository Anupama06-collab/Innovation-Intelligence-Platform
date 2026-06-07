function LogoAnalysis({ logoResult }) {

  if (!logoResult)
    return null;

  return (

    <div>

      <h2>
        Logo Similarity Analysis
      </h2>

      <div className="logo-section">

        <div className="logo-risk-card">

          <h3>
            Logo Risk
          </h3>

          <h1>
            {logoResult.logo_risk}
          </h1>

        </div>

        <div className="logo-match-card">

          <h3>
            Top Match
          </h3>

          <h2>
            {logoResult.top_match?.brand}
          </h2>

          <div className="similarity-badge">

            {logoResult.top_match?.similarity}%

          </div>

        </div>

      </div>

      <h3>
        Similar Logos
      </h3>

      <div className="cards-container">

        {

          logoResult.similar_logos?.map(
            (logo, index) => (

              <div
                key={index}
                className="logo-card"
              >

                <h3>
                  {logo.brand}
                </h3>

                <p>
                  {logo.filename}
                </p>

                <div className="similarity-badge">

                  {logo.similarity}%

                </div>

              </div>

            )
          )

        }

      </div>

    </div>

  );

}

export default LogoAnalysis;