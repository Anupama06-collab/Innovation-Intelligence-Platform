import {

  PieChart,
  Pie,
  Cell,
  Tooltip,
  ResponsiveContainer

} from "recharts";

function PatentLandscapeChart({

  data

}) {

  if (!data)
    return null;

  const COLORS = [

    "#00C49F",
    "#0088FE",
    "#FFBB28",
    "#FF8042",
    "#AA66CC",
    "#FF4444"

  ];

  return (

    <div className="chart-container">

      <h2>
        Patent Landscape
      </h2>

      <ResponsiveContainer
        width="100%"
        height={350}
      >

        <PieChart>

          <Pie

            data={data}

            dataKey="value"

            nameKey="name"

            outerRadius={120}

            label

          >

            {

              data.map(

                (
                  entry,
                  index
                ) => (

                  <Cell

                    key={index}

                    fill={
                      COLORS[
                        index %
                        COLORS.length
                      ]
                    }

                  />

                )

              )

            }

          </Pie>

          <Tooltip />

        </PieChart>

      </ResponsiveContainer>

    </div>

  );

}

export default PatentLandscapeChart;