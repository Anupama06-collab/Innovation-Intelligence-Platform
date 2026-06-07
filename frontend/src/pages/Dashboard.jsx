import { useState } from "react";
import API from "../services/api.js";
import SummaryCards from "../components/SummaryCards";
import InnovationMetrics from "../components/InnovationMetrics";
import FutureNoveltyChart from "../components/FutureNoveltyChart";
import PatentCards from "../components/PatentCards";
import ResearchCards from "../components/ResearchCards";
import InnovationCards from "../components/InnovationCards";
import RiskDashboard from "../components/RiskDashboard";
import TrademarkAnalysis from "../components/TrademarkAnalysis";
import LogoAnalysis from "../components/LogoAnalysis";
import ResearchTrendCards
from "../components/ResearchTrendCards";
// import ResearchScoreCard
// from "../components/ResearchScoreCard";
import TopPatentMatch
from "../components/TopPatentMatch";
import TopResearchMatch
from "../components/TopResearchMatch";
import GapAnalysisCard
from "../components/GapAnalysisCard";
import InnovationOpportunityCard
from "../components/InnovationOpportunityCard";
import PatentLandscapeChart
from "../components/PatentLandscapeChart";

import PatentTrendChart
from "../components/PatentTrendChart";
import ExecutiveSummaryCard
from "../components/ExecutiveSummaryCard";
function Dashboard() {

  const [idea, setIdea] = useState("");
  const [result, setResult] = useState(null);
  const [logoFile, setLogoFile] = useState(null);
  const [logoResult, setLogoResult] = useState(null);

  const analyzeIdea = async () => {

  try {

    const response = await API.post(
      "/analyze",
      {
        idea
      }
    );

    console.log(
      "API RESPONSE:",
      response.data
    );

    setResult(
      response.data
    );

  } catch (error) {

    console.error(
      "Analyze Error:",
      error
    );

  }

};

  const analyzeLogo = async () => {
    if (!logoFile) return;
    const formData = new FormData();
    formData.append("file", logoFile);
    try {
      const response = await API.post(
        "/analyze-logo",
        formData,
        {
          headers: {
            "Content-Type": "multipart/form-data"
          }
        }
      );
      setLogoResult(response.data);
    } catch (error) {
      console.error(error);
    }
  };

  return (

    <div className="dashboard">

      <h1>
        AI Innovation Intelligence Platform
      </h1>

      <textarea
        placeholder="Enter startup idea..."
        value={idea}
        onChange={(e) =>
          setIdea(e.target.value)
        }
      />

      <br />

      <button onClick={analyzeIdea}>
        Analyze Idea
      </button>
      <br />
<br />

<input
  type="file"
  onChange={(e) =>
    setLogoFile(
      e.target.files[0]
    )
  }
/>

<button
  onClick={analyzeLogo}
>
  Analyze Logo
</button>

      {result && (

  <div>

    <h2>
      Analysis Result
    </h2>
    <ExecutiveSummaryCard

  summary={
    result?.executive_summary
  }

/>

    <SummaryCards
      result={result}
    />

    <InnovationMetrics
      result={result}
    />

    <FutureNoveltyChart
      futureNovelty={
        result?.future_novelty
      }
    />

    <InnovationCards
      innovations={
        result?.genai_innovations
      }
    />

    <RiskDashboard
      result={result}
    />

    <TrademarkAnalysis
      trademark={
        result?.trademark_analysis
      }
    />

    <LogoAnalysis
      logoResult={logoResult}
    />

    <ResearchCards
      papers={
        result?.research_papers
      }
    />

    <PatentCards
      patents={
        result?.related_patents
      }
    />
    <PatentLandscapeChart

  data={
    result?.patent_landscape
  }

/>
<PatentTrendChart

  trend={
    result?.patent_trend
  }

/>

    <div className="top-matches-grid">

      <TopResearchMatch
        papers={
          result?.research_papers
        }
      />

      <TopPatentMatch
        patents={
          result?.related_patents
        }
      />

    </div>

    <GapAnalysisCard
      gap={
        result?.gap_opportunity
      }
    />
    <InnovationOpportunityCard

  opportunity={
    result.innovation_opportunity
  }

/>
    <ResearchTrendCards
      trends={
        result?.research_trends
      }
    />

  </div>

)}

    </div>

  );

}

export default Dashboard;