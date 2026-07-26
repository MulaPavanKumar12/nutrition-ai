import React, { useEffect, useState } from "react";
import api from "../api/client";
import MacroSummary from "../components/MacroSummary";

export default function AnalyzeFood() {
  const [mode, setMode] = useState("image"); // "image" | "manual"
  const [imageFile, setImageFile] = useState(null);
  const [imagePreview, setImagePreview] = useState(null);
  const [foodList, setFoodList] = useState([]);
  const [selections, setSelections] = useState([{ food: "", grams: 100 }]);
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  useEffect(() => {
    api.get("/food/list").then((res) => setFoodList(res.data.foods));
  }, []);

  const handleImageChange = (e) => {
    const file = e.target.files[0];
    if (!file) return;
    setImageFile(file);
    setImagePreview(URL.createObjectURL(file));
    setResult(null);
    setError("");
  };

  const analyzeImage = async () => {
    if (!imageFile) return;
    setLoading(true);
    setError("");
    try {
      const formData = new FormData();
      formData.append("file", imageFile);
      const res = await api.post("/food/analyze-image", formData, {
        headers: { "Content-Type": "multipart/form-data" },
      });
      setResult(res.data);
    } catch (err) {
      setError(err.response?.data?.detail || "Analysis failed. Please try again.");
    } finally {
      setLoading(false);
    }
  };

  const analyzeManual = async () => {
    setLoading(true);
    setError("");
    try {
      const valid = selections.filter((s) => s.food && s.grams > 0);
      if (valid.length === 0) {
        setError("Pick at least one food item.");
        setLoading(false);
        return;
      }
      const res = await api.post("/food/select", { selections: valid });
      setResult(res.data);
    } catch (err) {
      setError(err.response?.data?.detail || "Something went wrong.");
    } finally {
      setLoading(false);
    }
  };

  const updateSelection = (index, key, value) => {
    const copy = [...selections];
    copy[index][key] = value;
    setSelections(copy);
  };

  const addSelectionRow = () => setSelections([...selections, { food: "", grams: 100 }]);
  const removeSelectionRow = (index) => setSelections(selections.filter((_, i) => i !== index));

  return (
    <div className="max-w-3xl mx-auto px-6 py-12">
      <h1 className="font-display text-3xl text-forest-900 mb-1">Analyze your food</h1>
      <p className="text-forest-700/70 mb-8 text-sm">
        Upload a photo for AI-powered analysis, or pick foods manually from the list.
      </p>

      <div className="flex gap-2 mb-6">
        <button
          onClick={() => {
            setMode("image");
            setResult(null);
            setError("");
          }}
          className={mode === "image" ? "btn-primary text-sm" : "btn-secondary text-sm"}
        >
          📷 Upload photo
        </button>
        <button
          onClick={() => {
            setMode("manual");
            setResult(null);
            setError("");
          }}
          className={mode === "manual" ? "btn-primary text-sm" : "btn-secondary text-sm"}
        >
          📝 Select foods
        </button>
      </div>

      {mode === "image" && (
        <div className="card p-6 mb-8">
          <label className="block border-2 border-dashed border-forest-900/20 rounded-xl p-8 text-center cursor-pointer hover:border-citrus-500 transition-colors">
            <input type="file" accept="image/jpeg,image/png,image/webp" className="hidden" onChange={handleImageChange} />
            {imagePreview ? (
              <img src={imagePreview} alt="Food preview" className="max-h-64 mx-auto rounded-lg object-contain" />
            ) : (
              <p className="text-forest-700/60 text-sm">Click to choose a food photo (JPEG, PNG, or WebP)</p>
            )}
          </label>
          <button onClick={analyzeImage} disabled={!imageFile || loading} className="btn-primary w-full mt-4">
            {loading ? "Analyzing with AI..." : "Analyze photo"}
          </button>
          <p className="text-xs text-forest-700/50 mt-3">
            Uses Claude's vision to identify food and estimate portions - always double-check
            against packaging or a nutrition database for medical or strict dietary needs.
          </p>
        </div>
      )}

      {mode === "manual" && (
        <div className="card p-6 mb-8 space-y-3">
          {selections.map((sel, i) => (
            <div key={i} className="flex gap-3 items-end">
              <div className="flex-1">
                <label className="label-text">Food</label>
                <select
                  className="input-field"
                  value={sel.food}
                  onChange={(e) => updateSelection(i, "food", e.target.value)}
                >
                  <option value="">Select a food</option>
                  {foodList.map((f) => (
                    <option key={f} value={f}>
                      {f}
                    </option>
                  ))}
                </select>
              </div>
              <div className="w-28">
                <label className="label-text">Grams</label>
                <input
                  type="number"
                  className="input-field"
                  value={sel.grams}
                  onChange={(e) => updateSelection(i, "grams", Number(e.target.value))}
                />
              </div>
              {selections.length > 1 && (
                <button onClick={() => removeSelectionRow(i)} className="text-berry-500 text-sm pb-2">
                  Remove
                </button>
              )}
            </div>
          ))}
          <button onClick={addSelectionRow} className="btn-secondary text-sm">
            + Add another food
          </button>
          <button onClick={analyzeManual} disabled={loading} className="btn-primary w-full mt-2">
            {loading ? "Calculating..." : "Calculate macros"}
          </button>
        </div>
      )}

      {error && <p className="text-berry-500 text-sm mb-4">{error}</p>}

      {result && (
        <>
          {result.confidence_note && (
            <p className="text-xs text-forest-700/60 mb-4 italic">{result.confidence_note}</p>
          )}
          <MacroSummary total={result.total} items={result.items} />
        </>
      )}
    </div>
  );
}
