export default function ScoreResult({ result }) {
  const colors = { LOW: "text-green-400 border-green-700", MEDIUM: "text-yellow-400 border-yellow-700", HIGH: "text-red-400 border-red-700" };
  return (
    <div className={`bg-gray-900 border rounded-2xl p-6 ${colors[result.risk_label]}`}>
      <p className="text-xs text-gray-500 mb-1">Risk Score</p>
      <p className="text-4xl font-bold">{result.risk_score}</p>
      <p className={`text-sm font-medium mt-1`}>{result.risk_label} RISK</p>
      <p className="text-xs text-gray-500 mt-3">
        Probability of Default: <span className="text-white font-medium">{(result.probability_of_default * 100).toFixed(1)}%</span>
      </p>
    </div>
  );
}
