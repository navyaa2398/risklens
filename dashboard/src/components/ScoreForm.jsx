import { useState } from "react";

const FIELDS = [
  { key: "age", label: "Age", type: "number" },
  { key: "income", label: "Annual Income ($)", type: "number" },
  { key: "debt_ratio", label: "Debt Ratio", type: "number", step: "0.01" },
  { key: "num_late_payments", label: "Late Payments", type: "number" },
  { key: "credit_utilization", label: "Credit Utilization", type: "number", step: "0.01" },
  { key: "employment_years", label: "Years Employed", type: "number" },
];

export default function ScoreForm({ onSubmit }) {
  const [form, setForm] = useState({ age: 35, income: 55000, debt_ratio: 0.42,
    num_late_payments: 2, credit_utilization: 0.65, employment_years: 7 });

  return (
    <div className="bg-gray-900 border border-gray-800 rounded-2xl p-6">
      <h2 className="text-sm font-medium text-gray-300 mb-4">Applicant Details</h2>
      <div className="space-y-3">
        {FIELDS.map((f) => (
          <div key={f.key}>
            <label className="text-xs text-gray-500 block mb-1">{f.label}</label>
            <input type={f.type} step={f.step || "1"} value={form[f.key]}
              onChange={(e) => setForm((p) => ({ ...p, [f.key]: parseFloat(e.target.value) || 0 }))}
              className="w-full bg-gray-800 border border-gray-700 rounded-lg px-3 py-2 text-sm text-white focus:outline-none focus:border-blue-500" />
          </div>
        ))}
      </div>
      <button onClick={() => onSubmit(form)}
        className="w-full mt-5 bg-blue-600 hover:bg-blue-500 text-white py-2.5 rounded-xl text-sm font-medium">
        Score Applicant
      </button>
    </div>
  );
}
