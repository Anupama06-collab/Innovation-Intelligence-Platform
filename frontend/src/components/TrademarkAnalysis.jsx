function TrademarkAnalysis({ trademark }) {

  if (!trademark)
    return null;

  return (

    <div>

      <h2>
        Trademark Analysis
      </h2>

      <div className="trademark-container">

        <div className="trademark-summary">

          <h3>
            Conflict Level
          </h3>

          <h3>
  {trademark?.risk_level}
</h3>


        </div>

        <div className="trademark-list">

          {

            trademark.similar_trademarks?.map(
              (item, index) => (

                <div
                  key={index}
                  className="trademark-card"
                >

                  <h3>
                    {item.name}
                  </h3>

                  <div className="similarity-badge">

                    {item.similarity}%

                  </div>

                </div>

              )
            )

          }

        </div>

      </div>

    </div>

  );

}

export default TrademarkAnalysis;