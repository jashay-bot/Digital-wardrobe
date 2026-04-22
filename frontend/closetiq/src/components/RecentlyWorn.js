// ============================================================
// RecentlyWorn.js — Shows the 5 most recently worn outfits
// Powered by the Stack data structure in the backend
// ============================================================

function RecentlyWorn({ recentlyWorn }) {

  // Don't show the panel if nothing has been worn yet
  if (recentlyWorn.length === 0) return null;

  // Pick an emoji based on category
  function getEmoji(outfit) {
    return outfit.category === "eastern" ? "👘" : "👔";
  }

  return (
    <div className="panel">
      <div className="panel-title">
        🕐 Recently Worn
        <span style={{fontSize: "12px", color: "#888", fontWeight: 400}}>
          (Stack — last worn on top)
        </span>
      </div>
      <div className="recently-worn-list">
        {recentlyWorn.map((outfit, index) => (
          <div key={index} className="worn-item">
            <div className="worn-item-circle">
              {getEmoji(outfit)}
            </div>
            <div className="worn-item-name">{outfit.name}</div>
          </div>
        ))}
      </div>
    </div>
  );
}

export default RecentlyWorn;
