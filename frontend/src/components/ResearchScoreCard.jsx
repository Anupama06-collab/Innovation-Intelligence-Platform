// function ResearchScoreCard({ papers }) {

//   if (!papers || papers.length === 0)
//     return null;

//   const topPaper = papers[0];

//   return (

//     <div>

//       <h2>
//         Top Research Match
//       </h2>

//       <div className="card">

//         <h3>
//           {topPaper.title}
//         </h3>

//         <p>
//           Similarity:
//           {" "}
//           {(topPaper.similarity * 100)
//             .toFixed(1)}%
//         </p>

//         <p>
//           Research Score:
//           {" "}
//           {(topPaper.research_score * 100)
//             .toFixed(1)}%
//         </p>

//         <p>
//           Citations:
//           {" "}
//           {topPaper.citations}
//         </p>

//       </div>

//     </div>

//   );

// }

// export default ResearchScoreCard;