import React from "react";
import { Routes, Route } from "react-router-dom";
import NavBar from "./components/NavBar";
import AnalyzeFood from "./pages/AnalyzeFood";
import MealPlan from "./pages/MealPlan";

export default function App() {
  return (
    <>
      <NavBar />
      <main className="min-h-[calc(100vh-73px)]">
        <Routes>
          <Route path="/" element={<AnalyzeFood />} />
          <Route path="/meal-plan" element={<MealPlan />} />
        </Routes>
      </main>
    </>
  );
}
