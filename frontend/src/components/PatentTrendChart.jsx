import {

  LineChart,
  Line,
  XAxis,
  YAxis,
  Tooltip,
  CartesianGrid,
  ResponsiveContainer

} from "recharts";

function PatentTrendChart({

  trend

}) {

  if (!trend)
    return null;

  return (

    <div className="chart-container">

      <h2>

        Patent Trend Analysis

      </h2>

      <ResponsiveContainer
        width="100%"
        height={350}
      >

        <LineChart
          data={trend}
        >

          <CartesianGrid />

          <XAxis
            dataKey="year"
          />

          <YAxis />

          <Tooltip />

          <Line

            type="monotone"

            dataKey="count"

          />

        </LineChart>

      </ResponsiveContainer>

    </div>

  );

}

export default PatentTrendChart;