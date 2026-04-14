export default function ShapChart({ factors }) {
  if (!factors?.length) return null;
  const max = Math.max(...factors.map((f) => Math.abs(f.impact)));
  return (
    <div className="bg-gray-900 border border-gray-800 rounded-2xl p-6">
      <p className="text-xs font-medium text-gray-500 uppercase tracking-wider mb-4">Top Risk Factors (SHAP)</p>
      <div className="space-y-3">
        {factors.map((f) => (
          <div key={f.feature}>
            <div className="flex justify-between text-xs text-gray-400 mb-1">
              <span>{f.feature}</span><span className={f.impact > 0 ? "text-red-400" : "text-green-400"}>{f.impact > 0 ? "+" : ""}{f.impact.toFixed(3)}</span>
            </div>
            <div className="h-2 bg-gray-800 rounded-full overflow-hidden">
              <div className={`h-full rounded-full ${f.impact > 0 ? "bg-red-500" : "bg-green-500"}`}
                style={{ width: `${(Math.abs(f.impact) / max) * 100}%` }} />
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}
