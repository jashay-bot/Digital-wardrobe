# ============================================================
# sorting.py
# Two sorting algorithms written from scratch.
# Both sort a list of outfit dictionaries by a chosen field.
# Your professor can see both implementations clearly here.
# ============================================================


# ─────────────────────────────────────────
#  BUBBLE SORT
# ─────────────────────────────────────────

def bubble_sort(outfits, sort_by="name"):
    """
    Sorts a list of outfit dictionaries using Bubble Sort.

    How it works:
      - Loop through the list repeatedly
      - Compare each pair of neighbours
      - If they are in the wrong order, swap them
      - After each full pass, the largest unsorted item
        has "bubbled up" to its correct position
      - Repeat until no swaps happen (list is sorted)

    sort_by → the outfit field to sort by: "name", "color", or "season"

    Time complexity: O(n²) — slow on large lists but simple to understand
    """

    # Make a copy so we don't modify the original list
    arr = list(outfits)
    n = len(arr)

    # Outer loop: we need up to n-1 passes
    for i in range(n - 1):

        # Track if any swap happened in this pass
        swapped = False

        # Inner loop: compare neighbours
        # After each pass, the last i items are already sorted
        # so we don't need to check them again
        for j in range(n - 1 - i):

            # Get the value to compare for both neighbours
            # .lower() makes it case-insensitive
            val_left  = str(arr[j].get(sort_by, "")).lower()
            val_right = str(arr[j + 1].get(sort_by, "")).lower()

            # If left is greater than right, they are in wrong order
            if val_left > val_right:
                # Swap them using Python's tuple swap
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True

        # If no swaps happened, the list is already sorted
        # We can stop early — no need to keep looping
        if not swapped:
            break

    return arr


# ─────────────────────────────────────────
#  MERGE SORT
# ─────────────────────────────────────────

def merge_sort(outfits, sort_by="name"):
    """
    Sorts a list of outfit dictionaries using Merge Sort.

    How it works:
      - If the list has 1 or 0 items it is already sorted — return it
      - Otherwise split the list exactly in half
      - Recursively sort the left half
      - Recursively sort the right half
      - Merge the two sorted halves back into one sorted list

    sort_by → the outfit field to sort by: "name", "color", or "season"

    Time complexity: O(n log n) — much faster than bubble sort on large lists
    """

    # Base case: a list of 0 or 1 items is already sorted
    if len(outfits) <= 1:
        return list(outfits)

    # Find the middle index and split into two halves
    mid = len(outfits) // 2          # // is integer division (no decimals)
    left_half  = outfits[:mid]       # everything before the middle
    right_half = outfits[mid:]       # everything from middle onwards

    # Recursively sort each half
    # This keeps splitting until every piece has 1 item
    sorted_left  = merge_sort(left_half,  sort_by)
    sorted_right = merge_sort(right_half, sort_by)

    # Merge the two sorted halves into one sorted list
    return _merge(sorted_left, sorted_right, sort_by)


def _merge(left, right, sort_by):
    """
    Helper function for merge sort.
    Takes two already-sorted lists and merges them into one sorted list.

    Think of it like two sorted piles of cards:
      - Look at the top of each pile
      - Take the smaller one and put it in the result
      - Repeat until both piles are empty
    """
    result = []   # this will hold the merged sorted list
    i = 0         # pointer for left list
    j = 0         # pointer for right list

    # Keep going while both lists still have items
    while i < len(left) and j < len(right):

        # Get the values to compare
        val_left  = str(left[i].get(sort_by,  "")).lower()
        val_right = str(right[j].get(sort_by, "")).lower()

        # Take the smaller value and add it to result
        if val_left <= val_right:
            result.append(left[i])
            i += 1   # move left pointer forward
        else:
            result.append(right[j])
            j += 1   # move right pointer forward

    # One list may still have remaining items — add them all
    # (they are already sorted so just extend)
    result.extend(left[i:])
    result.extend(right[j:])

    return result


# ─────────────────────────────────────────
#  SORT DISPATCHER
# ─────────────────────────────────────────

def sort_outfits(outfits, sort_by="name", algorithm="bubble"):
    """
    Main function called by the Flask API.
    Chooses which sorting algorithm to use based on the
    'algorithm' parameter the frontend sends.

    outfits   → list of outfit dictionaries
    sort_by   → "name", "color", or "season"
    algorithm → "bubble" or "merge"

    Returns a sorted list of outfit dictionaries.
    """
    if algorithm == "merge":
        return merge_sort(outfits, sort_by)
    else:
        return bubble_sort(outfits, sort_by)  # default to bubble
    