// ============================================================
// App.js — The main component that holds everything together
// This is the root of the React app. It manages the main
// state and renders all other components.
// ============================================================

import { useState, useEffect } from "react";
import axios from "axios";
import "./App.css";

// Import all our components
import Navbar from "./components/Navbar";
import OutfitCard from "./components/OutfitCard";
import AddOutfitForm from "./components/AddOutfitForm";
import SearchBar from "./components/SearchBar";
import RecentlyWorn from "./components/RecentlyWorn";
import WeeklyPlanner from "./components/WeeklyPlanner";

// The Flask backend URL — all API calls go here
const API = "http://127.0.0.1:5000";

function App() {
  // ── State variables ──
  // useState() creates a variable that React watches.
  // When it changes, React automatically re-renders the UI.

  const [outfits, setOutfits]           = useState([]);        // all outfits from hash map
  const [activeTab, setActiveTab]       = useState("all");     // "all", "eastern", "western"
  const [showForm, setShowForm]         = useState(false);     // show/hide add outfit modal
  const [searchResults, setSearchResults] = useState(null);   // null = no search active
  const [sortBy, setSortBy]             = useState("");        // "name", "color", "season"
  const [algorithm, setAlgorithm]       = useState("bubble"); // "bubble" or "merge"
  const [loading, setLoading]           = useState(true);      // loading state
  const [recentlyWorn, setRecentlyWorn] = useState([]);        // recently worn from stack
  const [weeklyPlan, setWeeklyPlan]     = useState([]);        // weekly plan from queue

  // ── Fetch outfits from Flask when app loads ──
  useEffect(() => {
    fetchOutfits();
    fetchRecentlyWorn();
    fetchWeeklyPlan();
  }, []); // empty [] means run once when app first loads

  // ── Fetch outfits again when tab, sort, or algorithm changes ──
  useEffect(() => {
    if (searchResults === null) {
      fetchOutfits();
    }
  }, [activeTab, sortBy, algorithm]);

  // ── API Functions ──

  // Fetches all outfits from the backend
  async function fetchOutfits() {
    setLoading(true);
    try {
      // Build the URL with optional query parameters
      let url = `${API}/outfits?`;
      if (activeTab !== "all") url += `category=${activeTab}&`;
      if (sortBy)              url += `sort_by=${sortBy}&algorithm=${algorithm}`;

      const response = await axios.get(url);
      setOutfits(response.data.outfits);
    } catch (error) {
      console.error("Could not fetch outfits:", error);
    }
    setLoading(false);
  }

  // Fetches recently worn outfits (Stack)
  async function fetchRecentlyWorn() {
    try {
      const response = await axios.get(`${API}/worn`);
      setRecentlyWorn(response.data.recently_worn);
    } catch (error) {
      console.error("Could not fetch recently worn:", error);
    }
  }

  // Fetches the weekly plan (Queue)
  async function fetchWeeklyPlan() {
    try {
      const response = await axios.get(`${API}/planner`);
      setWeeklyPlan(response.data.plan);
    } catch (error) {
      console.error("Could not fetch weekly plan:", error);
    }
  }

  // Deletes an outfit by name
  async function handleDelete(name) {
    if (!window.confirm(`Delete "${name}"?`)) return;
    try {
      await axios.delete(`${API}/outfits/${encodeURIComponent(name)}`);
      fetchOutfits(); // refresh the list
    } catch (error) {
      console.error("Could not delete outfit:", error);
    }
  }

  // Marks an outfit as worn (pushes to Stack)
  async function handleWear(name) {
    try {
      await axios.post(`${API}/worn`, { name });
      fetchRecentlyWorn(); // refresh recently worn panel
    } catch (error) {
      console.error("Could not mark as worn:", error);
    }
  }

  // Called when a new outfit is added successfully
  function handleOutfitAdded() {
    setShowForm(false);
    fetchOutfits();
  }

  // Called when search returns results
  function handleSearchResults(results) {
    setSearchResults(results);
  }

  // Clears the search and goes back to normal view
  function handleClearSearch() {
    setSearchResults(null);
    fetchOutfits();
  }

  // Decides which outfits to display — search results or normal list
  const displayedOutfits = searchResults !== null ? searchResults : outfits;

  return (
    <div>
      {/* Top navigation bar */}
      <Navbar outfitCount={outfits.length} />

      <div className="main-container">

        {/* Recently Worn panel (Stack) */}
        <RecentlyWorn
          recentlyWorn={recentlyWorn}
        />

        {/* Weekly Planner panel (Queue) */}
        <WeeklyPlanner
          weeklyPlan={weeklyPlan}
          outfits={outfits}
          onPlanUpdated={fetchWeeklyPlan}
          API={API}
        />

        {/* Category tabs */}
        <div className="tabs">
          {["all", "eastern", "western"].map(tab => (
            <button
              key={tab}
              className={`tab-btn ${activeTab === tab ? "active" : ""}`}
              onClick={() => {
                setActiveTab(tab);
                setSearchResults(null); // clear search when switching tabs
              }}
            >
              {tab === "all"     ? "👗 All Outfits" :
               tab === "eastern" ? "🌿 Eastern"     : "👔 Western"}
            </button>
          ))}
          {/* Outfit count */}
          <span className="count-badge" style={{marginLeft: "auto", alignSelf: "center"}}>
            {displayedOutfits.length} outfits
          </span>
        </div>

        {/* Controls bar — search + sort + add button */}
        <div className="controls-bar">

          {/* Search bar */}
          <SearchBar
            API={API}
            onResults={handleSearchResults}
            onClear={handleClearSearch}
          />

          {/* Sort controls */}
          <div className="sort-controls">
            <span className="sort-label">Sort:</span>
            <select
              className="sort-select"
              value={sortBy}
              onChange={e => setSortBy(e.target.value)}
            >
              <option value="">None</option>
              <option value="name">Name</option>
              <option value="color">Color</option>
              <option value="season">Season</option>
            </select>

            {/* Algorithm toggle — Bubble vs Merge */}
            <div className="algo-toggle">
              <button
                className={`algo-btn ${algorithm === "bubble" ? "active" : ""}`}
                onClick={() => setAlgorithm("bubble")}
              >
                Bubble
              </button>
              <button
                className={`algo-btn ${algorithm === "merge" ? "active" : ""}`}
                onClick={() => setAlgorithm("merge")}
              >
                Merge
              </button>
            </div>
          </div>

          {/* Add outfit button */}
          <button className="add-btn" onClick={() => setShowForm(true)}>
            + Add Outfit
          </button>
        </div>

        {/* Outfit grid */}
        {loading ? (
          <div className="loading">Loading outfits...</div>
        ) : displayedOutfits.length === 0 ? (
          <div className="empty-state">
            <div className="empty-state-icon">👗</div>
            <p>No outfits found. Add your first outfit!</p>
          </div>
        ) : (
          <div className="outfit-grid">
            {displayedOutfits.map((outfit, index) => (
              <OutfitCard
                key={outfit.name + index}
                outfit={outfit}
                onDelete={handleDelete}
                onWear={handleWear}
              />
            ))}
          </div>
        )}
      </div>

      {/* Add outfit modal — shown when showForm is true */}
      {showForm && (
        <AddOutfitForm
          API={API}
          onSuccess={handleOutfitAdded}
          onClose={() => setShowForm(false)}
        />
      )}
    </div>
  );
}

export default App;