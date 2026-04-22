# ============================================================
# test_hash_map.py
# Run this file to confirm your HashMap works before moving on.
# Command: python test_hash_map.py
# ============================================================

# Import the HashMap we just built
from data_structures.hash_map import HashMap

print("=" * 45)
print("  ClosetIQ — Phase 1: Hash Map Tests")
print("=" * 45)


# --- Test 1: Insert and Retrieve ---
print("\n[Test 1] Insert and Retrieve by name")

wardrobe = HashMap()

# Add a sample Eastern outfit
wardrobe.insert("Blue Kurta", {
    "name": "Blue Kurta",
    "category": "eastern",
    "color": "blue",
    "season": "summer",
    "occasion": "casual",
    "image_url": "https://via.placeholder.com/200"
})

# Add a Western outfit
wardrobe.insert("Black Jeans", {
    "name": "Black Jeans",
    "category": "western",
    "color": "black",
    "season": "all",
    "occasion": "casual",
    "image_url": "https://via.placeholder.com/200"
})

# Add another Eastern
wardrobe.insert("Red Saree", {
    "name": "Red Saree",
    "category": "eastern",
    "color": "red",
    "season": "winter",
    "occasion": "formal",
    "image_url": "https://via.placeholder.com/200"
})

result = wardrobe.get("Blue Kurta")
if result and result["name"] == "Blue Kurta":
    print("  PASS — Found 'Blue Kurta' correctly")
else:
    print("  FAIL — Could not find 'Blue Kurta'")

result2 = wardrobe.get("Black Jeans")
if result2 and result2["category"] == "western":
    print("  PASS — Found 'Black Jeans' correctly")
else:
    print("  FAIL — 'Black Jeans' not found or wrong category")


# --- Test 2: Total count ---
print("\n[Test 2] Outfit count")
if wardrobe.count == 3:
    print(f"  PASS — Count is {wardrobe.count} (expected 3)")
else:
    print(f"  FAIL — Count is {wardrobe.count} (expected 3)")


# --- Test 3: Search by color ---
print("\n[Test 3] Search by color 'blue'")
blue_results = wardrobe.search_by_color("blue")
if len(blue_results) == 1 and blue_results[0]["name"] == "Blue Kurta":
    print("  PASS — Found 1 blue outfit: Blue Kurta")
else:
    print(f"  FAIL — Found {len(blue_results)} blue outfits (expected 1)")


# --- Test 4: Filter by category ---
print("\n[Test 4] Filter by category 'eastern'")
eastern = wardrobe.get_by_category("eastern")
if len(eastern) == 2:
    print(f"  PASS — Found {len(eastern)} eastern outfits")
else:
    print(f"  FAIL — Found {len(eastern)} eastern outfits (expected 2)")


# --- Test 5: Delete an outfit ---
print("\n[Test 5] Delete 'Black Jeans'")
deleted = wardrobe.delete("Black Jeans")
still_there = wardrobe.get("Black Jeans")
if deleted and still_there is None:
    print("  PASS — Deleted successfully, get() now returns None")
else:
    print("  FAIL — Delete did not work correctly")


# --- Test 6: Update an existing outfit ---
print("\n[Test 6] Update 'Blue Kurta' season to 'winter'")
wardrobe.insert("Blue Kurta", {
    "name": "Blue Kurta",
    "category": "eastern",
    "color": "blue",
    "season": "winter",   # changed from summer to winter
    "occasion": "casual",
    "image_url": "https://via.placeholder.com/200"
})
updated = wardrobe.get("Blue Kurta")
if updated and updated["season"] == "winter":
    print("  PASS — Season updated to 'winter' correctly")
else:
    print("  FAIL — Update did not work")


# --- Test 7: Missing key returns None ---
print("\n[Test 7] Get a non-existent outfit")
missing = wardrobe.get("Purple Sherwani")
if missing is None:
    print("  PASS — Returns None for outfit that doesn't exist")
else:
    print("  FAIL — Should have returned None")


# --- Summary ---
print("\n" + "=" * 45)
print("  All tests complete. Fix any FAIL before Phase 2.")
print("=" * 45)