function PatentCards({ patents }) {

  if (!patents || patents.length === 0) {

    return (

      <div>

        <h2>
          Patent Intelligence
        </h2>

        <p>
          No patents found
        </p>

      </div>

    );

  }

  return (

    <div>

      <h2>
        Patent Intelligence
      </h2>

      <div className="cards-container">

        {

          patents.map(

            (patent, index) => (

              <div
                key={index}
                className="card patent-card"
              >

                <h3>
                  {patent.title}
                </h3>

                <p>

                  <strong>
                    Domain:
                  </strong>

                  {" "}

                  {patent.domain}

                </p>

                <p>

                  <strong>
                    Similarity:
                  </strong>

                  {" "}

                  {
                    (
                      patent.similarity * 100
                    ).toFixed(1)
                  }%

                </p>

                <a

                  href={patent.url}

                  target="_blank"

                  rel="noreferrer"

                >
                  Open Patent
                </a>

              </div>

            )

          )

        }

      </div>

    </div>

  );

}

export default PatentCards;