// ============================================================
// OutfitCard.js — Displays a single outfit as a card
// Shows image, name, category badge, color, season, occasion
// Has buttons to mark as worn or delete
// ============================================================

function OutfitCard({ outfit, onDelete, onWear }) {

  // Pick an emoji based on category for the placeholder image
  const categoryEmoji = outfit.category === "eastern" ? "👘" : "👔";

  return (
    <div className="outfit-card">

      {/* Image — show actual image or a placeholder */}
      {outfit.image_url && outfit.image_url !== "https://via.placeholder.com/200" ? (
        <img
          src={outfit.image_url}
          alt={outfit.name}
          className="outfit-card-image"
          onError={e => { e.target.style.display = 'none'; }}
        />
      ) : (
        <div className="outfit-card-image-placeholder">
          {categoryEmoji}
        </div>
      )}

      {/* Card body */}
      <div className="outfit-card-body">

        {/* Outfit name */}
        <div className="outfit-card-name">{outfit.name}</div>

        {/* Tags row — category, color, season */}
        <div className="outfit-card-tags">
          <span className={`badge badge-${outfit.category}`}>
            {outfit.category}
          </span>
          <span className="badge badge-color">
            {outfit.color}
          </span>
          <span className="badge badge-season">
            {outfit.season}
          </span>
        </div>

        {/* Occasion */}
        <div className="outfit-card-occasion">
          📅 {outfit.occasion}
        </div>

        {/* Action buttons */}
        <div className="outfit-card-actions">
          <button
            className="btn-wear"
            onClick={() => onWear(outfit.name)}
          >
            ✓ Worn Today
          </button>
          <button
            className="btn-delete"
            onClick={() => onDelete(outfit.name)}
          >
            🗑
          </button>
        </div>
      </div>
    </div>
  );
}

export default OutfitCard;