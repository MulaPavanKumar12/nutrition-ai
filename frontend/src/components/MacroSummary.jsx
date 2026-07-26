import React from "react";

const MACRO_COLORS = {
  calories: "bg-forest-800",
  protein: "bg-berry-500",
  fat: "bg-citrus-500",
  carbs: "bg-forest-600",
};

export default function MacroSummary({ total, items }) {
  return (
    <div>
      <div className="grid grid-cols-4 gap-3 mb-6">
        {["calories", "protein", "fat", "carbs"].map((key) => (
          <div key={key} className="card p-4 text-center">
            <p className="text-xs uppercase tracking-wide text-forest-700/60 mb-1">
              {key === "calories" ? "kcal" : key}
            </p>
            <p className="font-display text-2xl text-forest-900">
              {total[key]}
              {key !== "calories" && <span className="text-sm">g</span>}
            </p>
          </div>
        ))}
      </div>

      {items?.length > 0 && (
        <div className="card p-5">
          <h3 className="font-display text-lg mb-3">Detected items</h3>
          <div className="divide-y divide-forest-900/5">
            {items.map((item, i) => (
              <div key={i} className="py-3 flex items-center justify-between text-sm">
                <div>
                  <p className="font-medium text-forest-900">{item.name || item.food}</p>
                  <p className="text-forest-700/60 text-xs">
                    ~{item.estimated_grams || item.grams}g
                  </p>
                </div>
                <div className="flex gap-3 text-xs">
                  <span className="pill">{item.calories} kcal</span>
                  <span className="pill">{item.protein}g protein</span>
                  <span className="pill">{item.fat}g fat</span>
                  <span className="pill">{item.carbs}g carbs</span>
                </div>
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  );
}
