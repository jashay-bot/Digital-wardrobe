# ============================================================
# test_sorting.py
# Tests both sorting algorithms before connecting to Flask.
# Command: python test_sorting.py
# ============================================================

from algorithms.sorting import bubble_sort, merge_sort, sort_outfits

print("=" * 45)
print("  ClosetIQ — Phase 3: Sorting Tests")
print("=" * 45)

# Sample outfits to sort
outfits = [
    {"name": "Red Saree",       "color": "red",   "season": "winter", "category": "eastern"},
    {"name": "Blue Kurta",      "color": "blue",  "season": "summer", "category": "eastern"},
    {"name": "Black Jeans",     "color": "black", "season": "all",    "category": "western"},
    {"name": "Abaya",           "color": "black", "season": "all",    "category": "eastern"},
    {"name": "White Sherwani",  "color": "white", "season": "winter", "category": "eastern"},
]

# Test 1 — Bubble sort by name
print("\n[Test 1] Bubble sort by name")
result = bubble_sort(outfits, "name")
names = [o["name"] for o in result]
expected_first = "Abaya"
if names[0] == expected_first:
    print(f"  PASS — First item is '{names[0]}' (alphabetically first)")
    print(f"  Order: {' → '.join(names)}")
else:
    print(f"  FAIL — First item is '{names[0]}', expected '{expected_first}'")

# Test 2 — Merge sort by name
print("\n[Test 2] Merge sort by name")
result2 = merge_sort(outfits, "name")
names2 = [o["name"] for o in result2]
if names2 == names:
    print(f"  PASS — Merge sort gives same result as bubble sort")
else:
    print(f"  FAIL — Results differ between algorithms")

# Test 3 — Sort by color
print("\n[Test 3] Bubble sort by color")
result3 = bubble_sort(outfits, "color")
colors = [o["color"] for o in result3]
if colors[0] == "black":
    print(f"  PASS — First color is '{colors[0]}' (alphabetically first)")
    print(f"  Order: {' → '.join(colors)}")
else:
    print(f"  FAIL — First color is '{colors[0]}', expected 'black'")

# Test 4 — Sort by season
print("\n[Test 4] Merge sort by season")
result4 = merge_sort(outfits, "season")
seasons = [o["season"] for o in result4]
if seasons[0] == "all":
    print(f"  PASS — First season is '{seasons[0]}' (alphabetically first)")
    print(f"  Order: {' → '.join(seasons)}")
else:
    print(f"  FAIL — First season is '{seasons[0]}', expected 'all'")

# Test 5 — sort_outfits dispatcher
print("\n[Test 5] sort_outfits dispatcher selects correct algorithm")
r_bubble = sort_outfits(outfits, "name", "bubble")
r_merge  = sort_outfits(outfits, "name", "merge")
if [o["name"] for o in r_bubble] == [o["name"] for o in r_merge]:
    print("  PASS — Both algorithms produce identical sorted output")
else:
    print("  FAIL — Algorithms produced different results")

# Test 6 — Original list is not modified
print("\n[Test 6] Original list is unchanged after sorting")
original_first = outfits[0]["name"]
bubble_sort(outfits, "name")
if outfits[0]["name"] == original_first:
    print(f"  PASS — Original list still starts with '{original_first}'")
else:
    print(f"  FAIL — Original list was modified")

print("\n" + "=" * 45)
print("  All tests complete. Fix any FAIL before Flask.")
print("=" * 45)
