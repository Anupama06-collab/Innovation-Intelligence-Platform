function InnovationCards({ innovations }) {

  if (!innovations)
    return null;

  return (

    <div>

      <h2>
        AI Innovation Recommendations
      </h2>

      <div className="innovation-card">

        <pre>

          {innovations}

        </pre>

      </div>

    </div>

  );

}

export default InnovationCards;