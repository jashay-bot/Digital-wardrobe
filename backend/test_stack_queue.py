# ============================================================
# test_stack_queue.py
# Run this to confirm Stack and Queue work correctly.
# Command: python test_stack_queue.py
# ============================================================

from data_structures.stack import Stack
from data_structures.queue import OutfitQueue

print("=" * 45)
print("  ClosetIQ — Phase 2: Stack + Queue Tests")
print("=" * 45)

# ─────────────────────────────────────────
#  STACK TESTS
# ─────────────────────────────────────────
print("\n── Stack Tests ──")

# Sample outfits to use in tests
kurta   = {"name": "Blue Kurta",  "category": "eastern", "color": "blue"}
jeans   = {"name": "Black Jeans", "category": "western", "color": "black"}
saree   = {"name": "Red Saree",   "category": "eastern", "color": "red"}
sherwani = {"name": "White Sherwani", "category": "eastern", "color": "white"}

# Test 1 — Push and peek
print("\n[Test 1] Push outfits and peek at top")
worn = Stack()
worn.push(kurta)
worn.push(jeans)
worn.push(saree)

top = worn.peek()
if top["name"] == "Red Saree":
    print("  PASS — Top of stack is 'Red Saree' (last worn)")
else:
    print(f"  FAIL — Top is '{top['name']}', expected 'Red Saree'")

# Test 2 — Size
print("\n[Test 2] Stack size")
if worn.size() == 3:
    print(f"  PASS — Size is {worn.size()} (expected 3)")
else:
    print(f"  FAIL — Size is {worn.size()} (expected 3)")

# Test 3 — Pop removes top
print("\n[Test 3] Pop removes the top outfit")
popped = worn.pop()
if popped["name"] == "Red Saree" and worn.size() == 2:
    print("  PASS — Popped 'Red Saree', size is now 2")
else:
    print("  FAIL — Pop did not work correctly")

# Test 4 — get_recent returns newest first
print("\n[Test 4] get_recent returns newest first")
worn.push(saree)
worn.push(sherwani)
recent = worn.get_recent(3)
if recent[0]["name"] == "White Sherwani":
    print(f"  PASS — Most recent is '{recent[0]['name']}'")
else:
    print(f"  FAIL — Most recent should be 'White Sherwani'")

# Test 5 — Max size limit
print("\n[Test 5] Stack respects max_size limit")
small_stack = Stack(max_size=3)
small_stack.push(kurta)
small_stack.push(jeans)
small_stack.push(saree)
small_stack.push(sherwani)  # this should push out the oldest
if small_stack.size() == 3 and small_stack.items[0]["name"] == "Black Jeans":
    print("  PASS — Oldest outfit removed when max size reached")
else:
    print(f"  FAIL — Stack size is {small_stack.size()}, bottom is '{small_stack.items[0]['name']}'")

# Test 6 — Empty stack returns None
print("\n[Test 6] Empty stack returns None on peek and pop")
empty = Stack()
if empty.peek() is None and empty.pop() is None:
    print("  PASS — Both peek() and pop() return None on empty stack")
else:
    print("  FAIL — Empty stack should return None")


# ─────────────────────────────────────────
#  QUEUE TESTS
# ─────────────────────────────────────────
print("\n── Queue Tests ──")

# Test 7 — Enqueue and peek front
print("\n[Test 7] Enqueue outfits and peek at front")
planner = OutfitQueue()
planner.enqueue({"name": "Blue Kurta",  "day": "Monday"})
planner.enqueue({"name": "Black Jeans", "day": "Tuesday"})
planner.enqueue({"name": "Red Saree",   "day": "Wednesday"})

front = planner.peek()
if front["day"] == "Monday":
    print(f"  PASS — Front of queue is '{front['day']}' (first planned)")
else:
    print(f"  FAIL — Front is '{front['day']}', expected 'Monday'")

# Test 8 — Dequeue removes from front
print("\n[Test 8] Dequeue removes from the front")
served = planner.dequeue()
if served["day"] == "Monday" and planner.peek()["day"] == "Tuesday":
    print("  PASS — Monday dequeued, Tuesday is now at front")
else:
    print("  FAIL — Dequeue did not work correctly")

# Test 9 — Queue full at 7
print("\n[Test 9] Queue blocks when full (7 days)")
full_planner = OutfitQueue()
days = ["Mon","Tue","Wed","Thu","Fri","Sat","Sun"]
for day in days:
    full_planner.enqueue({"name": "Some Outfit", "day": day})
result = full_planner.enqueue({"name": "Extra", "day": "Mon again"})
if result == False and full_planner.size() == 7:
    print("  PASS — Queue refused 8th item, size stays at 7")
else:
    print(f"  FAIL — Queue size is {full_planner.size()}, expected 7")

# Test 10 — Clear resets the queue
print("\n[Test 10] Clear empties the queue")
full_planner.clear()
if full_planner.is_empty():
    print("  PASS — Queue is empty after clear()")
else:
    print("  FAIL — Queue should be empty after clear()")


print("\n" + "=" * 45)
print("  All tests complete. Fix any FAIL before Phase 3.")
print("=" * 45)
