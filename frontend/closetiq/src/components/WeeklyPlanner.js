// ============================================================
// WeeklyPlanner.js — Weekly outfit planner
// Powered by the Queue data structure in the backend
// ============================================================

import { useState } from "react";
import axios from "axios";

const DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"];

function WeeklyPlanner({ weeklyPlan, outfits, onPlanUpdated, API }) {
  const [selectedOutfit, setSelectedOutfit] = useState("");
  const [selectedDay,    setSelectedDay]    = useState("Monday");
  const [message,        setMessage]        = useState("");

  async function handleAddToPlan() {
    if (!selectedOutfit) return setMessage("Please select an outfit");
    try {
      await axios.post(`${API}/planner`, {
        name: selectedOutfit,
        day:  selectedDay
      });
      setMessage(`Added to ${selectedDay}!`);
      setSelectedOutfit("");
      onPlanUpdated();
      setTimeout(() => setMessage(""), 2000);
    } catch (err) {
      setMessage(err.response?.data?.error || "Could not add to plan");
    }
  }

  async function handleClearPlan() {
    if (!window.confirm("Clear the entire weekly plan?")) return;
    await axios.delete(`${API}/planner`);
    onPlanUpdated();
  }

  // Build a map of day → outfit name for easy display
  const planMap = {};
  weeklyPlan.forEach(entry => {
    planMap[entry.day] = entry.name;
  });

  return (
    <div className="panel">
      <div className="panel-title">
        📅 Weekly Outfit Planner
        <span style={{fontSize: "12px", color: "#888", fontWeight: 400}}>
          (Queue — first planned, first worn)
        </span>
        {weeklyPlan.length > 0 && (
          <button
            onClick={handleClearPlan}
            style={{marginLeft: "auto", fontSize: "12px",
              background: "none", border: "none", color: "#c62828",
              cursor: "pointer", fontWeight: 500}}
          >
            Clear Plan
          </button>
        )}
      </div>

      {/* 7-day grid */}
      <div className="planner-grid">
        {DAYS.map(day => (
          <div key={day} className="planner-day">
            <div className="planner-day-name">{day.slice(0, 3)}</div>
            {planMap[day] ? (
              <div className="planner-day-outfit">{planMap[day]}</div>
            ) : (
              <div className="planner-day-empty">—</div>
            )}
          </div>
        ))}
      </div>

      {/* Add to plan controls */}
      {outfits.length > 0 && weeklyPlan.length < 7 && (
        <div style={{display: "flex", gap: "8px", marginTop: "14px", flexWrap: "wrap"}}>
          <select
            className="sort-select"
            value={selectedDay}
            onChange={e => setSelectedDay(e.target.value)}
          >
            {DAYS.map(day => (
              <option key={day} value={day}>{day}</option>
            ))}
          </select>
          <select
            className="sort-select"
            style={{flex: 1}}
            value={selectedOutfit}
            onChange={e => setSelectedOutfit(e.target.value)}
          >
            <option value="">Select outfit...</option>
            {outfits.map(o => (
              <option key={o.name} value={o.name}>{o.name}</option>
            ))}
          </select>
          <button className="search-btn" onClick={handleAddToPlan}>
            Add to Plan
          </button>
        </div>
      )}

      {message && (
        <div className={message.includes("!") ? "success-message" : "error-message"}>
          {message}
        </div>
      )}
    </div>
  );
}

export default WeeklyPlanner;
