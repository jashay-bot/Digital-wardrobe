// ============================================================
// SearchBar.js — Search outfits by name or color
// Uses the Hash Map on the backend for instant lookup
// ============================================================

import { useState } from "react";
import axios from "axios";

function SearchBar({ API, onResults, onClear }) {
  const [query,     setQuery]     = useState("");
  const [field,     setField]     = useState("name"); // "name" or "color"
  const [searching, setSearching] = useState(false);

  async function handleSearch() {
    if (!query.trim()) return;
    setSearching(true);
    try {
      const response = await axios.get(
        `${API}/outfits/search?q=${encodeURIComponent(query)}&field=${field}`
      );
      onResults(response.data.results);
    } catch (error) {
      onResults([]);
    }
    setSearching(false);
  }

  function handleClear() {
    setQuery("");
    onClear();
  }

  // Allow pressing Enter to search
  function handleKeyDown(e) {
    if (e.key === "Enter") handleSearch();
  }

  return (
    <div className="search-container">
      <select
        className="search-select"
        value={field}
        onChange={e => setField(e.target.value)}
      >
        <option value="name">Name</option>
        <option value="color">Color</option>
      </select>
      <input
        className="search-input"
        placeholder={`Search by ${field}...`}
        value={query}
        onChange={e => setQuery(e.target.value)}
        onKeyDown={handleKeyDown}
      />
      <button className="search-btn" onClick={handleSearch}>
        {searching ? "..." : "Search"}
      </button>
      {query && (
        <button className="clear-btn" onClick={handleClear}>
          Clear
        </button>
      )}
    </div>
  );
}

export default SearchBar;
