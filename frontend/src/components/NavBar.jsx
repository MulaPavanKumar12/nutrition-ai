import React from "react";
import { Link, useLocation } from "react-router-dom";

const links = [
  { to: "/", label: "Analyze Food" },
  { to: "/meal-plan", label: "Meal Plan" },
];

export default function NavBar() {
  const location = useLocation();
  return (
    <header className="border-b border-forest-900/10 sticky top-0 z-20 bg-cream-50/90 backdrop-blur">
      <div className="max-w-5xl mx-auto flex items-center justify-between px-6 py-4">
        <Link to="/" className="flex items-center gap-2">
          <span className="text-citrus-500 text-xl">🍎</span>
          <span className="font-display text-lg text-forest-900 tracking-wide">Nutrition AI</span>
        </Link>
        <nav className="flex items-center gap-6 text-sm">
          {links.map((l) => (
            <Link
              key={l.to}
              to={l.to}
              className={`transition-colors ${
                location.pathname === l.to ? "text-citrus-500 font-semibold" : "hover:text-citrus-500"
              }`}
            >
              {l.label}
            </Link>
          ))}
        </nav>
      </div>
    </header>
  );
}
