// ============================================================
// AddOutfitForm.js — Modal form to add a new outfit
// Sends a POST request to Flask which stores it in the Hash Map
// ============================================================

import { useState } from "react";
import axios from "axios";

function AddOutfitForm({ API, onSuccess, onClose }) {

  // Form field state — one variable per field
  const [name,      setName]      = useState("");
  const [category,  setCategory]  = useState("eastern");
  const [color,     setColor]     = useState("");
  const [season,    setSeason]    = useState("summer");
  const [occasion,  setOccasion]  = useState("casual");
  const [imageUrl,  setImageUrl]  = useState("");
  const [error,     setError]     = useState("");
  const [loading,   setLoading]   = useState(false);

  // Called when the form is submitted
  async function handleSubmit() {
    setError("");

    // Basic validation
    if (!name.trim())  return setError("Outfit name is required");
    if (!color.trim()) return setError("Color is required");

    setLoading(true);
    try {
      // Send POST request to Flask
      await axios.post(`${API}/outfits`, {
        name:      name.trim(),
        category,
        color:     color.trim(),
        season,
        occasion,
        image_url: imageUrl.trim()
      });

      onSuccess(); // tell App.js it worked — closes form + refreshes

    } catch (err) {
      // Show error from Flask if any
      setError(err.response?.data?.error || "Could not add outfit");
    }
    setLoading(false);
  }

  return (
    <div className="modal-overlay">
      <div className="modal">
        <div className="modal-title">Add New Outfit</div>

        {/* Outfit Name */}
        <div className="form-group">
          <label className="form-label">Outfit Name *</label>
          <input
            className="form-input"
            placeholder="e.g. Blue Kurta, Black Jeans..."
            value={name}
            onChange={e => setName(e.target.value)}
          />
        </div>

        {/* Category + Color */}
        <div className="form-row">
          <div className="form-group">
            <label className="form-label">Category *</label>
            <select
              className="form-select"
              value={category}
              onChange={e => setCategory(e.target.value)}
            >
              <option value="eastern">Eastern</option>
              <option value="western">Western</option>
            </select>
          </div>
          <div className="form-group">
            <label className="form-label">Color *</label>
            <input
              className="form-input"
              placeholder="e.g. blue, red..."
              value={color}
              onChange={e => setColor(e.target.value)}
            />
          </div>
        </div>

        {/* Season + Occasion */}
        <div className="form-row">
          <div className="form-group">
            <label className="form-label">Season</label>
            <select
              className="form-select"
              value={season}
              onChange={e => setSeason(e.target.value)}
            >
              <option value="summer">Summer</option>
              <option value="winter">Winter</option>
              <option value="spring">Spring</option>
              <option value="autumn">Autumn</option>
              <option value="all">All Seasons</option>
            </select>
          </div>
          <div className="form-group">
            <label className="form-label">Occasion</label>
            <select
              className="form-select"
              value={occasion}
              onChange={e => setOccasion(e.target.value)}
            >
              <option value="casual">Casual</option>
              <option value="formal">Formal</option>
              <option value="wedding">Wedding</option>
              <option value="party">Party</option>
              <option value="work">Work</option>
              <option value="eid">Eid</option>
            </select>
          </div>
        </div>

        {/* Image URL */}
        <div className="form-group">
          <label className="form-label">Image URL (optional)</label>
          <input
            className="form-input"
            placeholder="https://... (paste an image link)"
            value={imageUrl}
            onChange={e => setImageUrl(e.target.value)}
          />
        </div>

        {/* Error message */}
        {error && <div className="error-message">{error}</div>}

        {/* Buttons */}
        <div className="modal-actions">
          <button
            className="btn-submit"
            onClick={handleSubmit}
            disabled={loading}
          >
            {loading ? "Adding..." : "Add Outfit"}
          </button>
          <button className="btn-cancel" onClick={onClose}>
            Cancel
          </button>
        </div>
      </div>
    </div>
  );
}

export default AddOutfitForm;
