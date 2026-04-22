// ============================================================
// Navbar.js — The top navigation bar
// Shows the app name and total outfit count
// ============================================================

function Navbar({ outfitCount }) {
  return (
    <nav className="navbar">
      <div>
        <div className="navbar-brand">ClosetIQ</div>
        <div className="navbar-subtitle">Smart Wardrobe Organizer</div>
      </div>
      <div style={{ color: "#a0a0c0", fontSize: "14px" }}>
        {outfitCount} outfits in wardrobe
      </div>
    </nav>
  );
}

export default Navbar;