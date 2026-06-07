import {
  LineChart,
  Line,
  XAxis,
  YAxis,
  Tooltip,
  CartesianGrid,
  ResponsiveContainer
} from "recharts";

function FutureNoveltyChart({

  futureNovelty

}) {

  if (
    !futureNovelty ||
    futureNovelty.length === 0
  ) {
    return null;
  }

  return (

    <div className="chart-container">

      <h2>
        Future Novelty Prediction
      </h2>

      <ResponsiveContainer
        width="100%"
        height={350}
      >

        <LineChart
          data={futureNovelty}
        >

          <CartesianGrid />

          <XAxis
            dataKey="year"
          />

          <YAxis
            domain={[0,100]}
          />

          <Tooltip />

          <Line
            type="monotone"
            dataKey="score"
          />

        </LineChart>

      </ResponsiveContainer>

    </div>

  );

}

export default FutureNoveltyChart;