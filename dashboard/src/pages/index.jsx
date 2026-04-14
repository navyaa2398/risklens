import { useState } from "react";
import ScoreForm from "../components/ScoreForm";
import ScoreResult from "../components/ScoreResult";
import ShapChart from "../components/ShapChart";

export default function Home() {
  const [result, setResult] = useState(null);

  const handleScore = async (formData) => {
    const res = await fetch("http://localhost:8000/api/score/", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(formData),
    });
    setResult(await res.json());
  };

  return (
    <div className="min-h-screen bg-gray-950 text-white p-8 max-w-4xl mx-auto">
      <h1 className="text-2xl font-semibold mb-2">RiskLens</h1>
      <p className="text-sm text-gray-400 mb-8">AI-powered credit risk scorer with SHAP explainability</p>
      <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
        <ScoreForm onSubmit={handleScore} />
        {result && (
          <div className="space-y-6">
            <ScoreResult result={result} />
            <ShapChart factors={result.explanation.top_factors} />
          </div>
        )}
      </div>
    </div>
  );
}
