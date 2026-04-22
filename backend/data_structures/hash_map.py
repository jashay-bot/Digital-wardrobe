# ============================================================
# hash_map.py
# A Hash Map (also called Hash Table) built from scratch.
# We use this to store all outfits and find them instantly
# by name or by color — no looping through the whole list.
# ============================================================


# ---------- Part 1: The Hash Function ----------

def hash_function(key, size):
    """
    Converts a string key (like "Blue Kurta") into a number
    between 0 and (size - 1). This number tells us WHICH
    bucket (slot) in our array to store the outfit.

    How it works:
      - Loop through every character in the key string
      - Get its ASCII number (ord('A') = 65, ord('a') = 97, etc.)
      - Add them all together
      - Use % size (modulo) to keep the result within bounds
    """
    total = 0
    for character in key:
        total = total + ord(character)  # ord() gives the ASCII number of a character
    return total % size  # % keeps the result between 0 and size-1


# ---------- Part 2: The HashMap Class ----------

class HashMap:
    """
    A HashMap that stores outfit data.
    Internally it uses a Python list (array) of fixed size.
    Each slot (bucket) in the array holds a list of (key, value) pairs
    so we can handle "collisions" — when two keys hash to the same slot.
    That technique is called "chaining".
    """

    def __init__(self, size=50):
        """
        Creates the empty hash map.
        size=50 means we have 50 buckets (slots) to store outfits.
        Each bucket starts as an empty list [].
        """
        self.size = size
        # Create a list of 50 empty lists — one list per bucket
        self.buckets = [[] for _ in range(self.size)]
        # Keep a count so we know how many outfits are stored
        self.count = 0

    def _get_index(self, key):
        """
        Private helper (the underscore means "internal use only").
        Takes a key string, runs it through the hash function,
        and returns the bucket index.
        """
        # Make the key lowercase so "Blue Kurta" and "blue kurta" are the same
        return hash_function(key.lower(), self.size)

    def insert(self, key, value):
        """
        Adds a new outfit to the hash map.
        key   → outfit name, e.g. "Blue Kurta"
        value → a dictionary with outfit details:
                { name, category, color, season, occasion, image_url }

        Steps:
          1. Find which bucket this key belongs in
          2. Check if this key already exists (if so, update it)
          3. If it's new, add it to the bucket
        """
        index = self._get_index(key)
        bucket = self.buckets[index]  # the list at this slot

        # Check if the key already exists in this bucket
        for i, (existing_key, existing_value) in enumerate(bucket):
            if existing_key == key.lower():
                # Key found — update the value instead of adding a duplicate
                bucket[i] = (key.lower(), value)
                return  # stop here, we're done

        # Key not found in this bucket — add it as a new entry
        bucket.append((key.lower(), value))
        self.count += 1  # one more outfit stored

    def get(self, key):
        """
        Finds and returns an outfit by its name (key).
        Returns the outfit dictionary if found, or None if not found.

        This is O(1) — constant time — because we go straight
        to the correct bucket without searching everything.
        """
        index = self._get_index(key)
        bucket = self.buckets[index]

        for existing_key, value in bucket:
            if existing_key == key.lower():
                return value  # found it!

        return None  # not in the hash map

    def delete(self, key):
        """
        Removes an outfit from the hash map by its name.
        Returns True if deleted, False if the key wasn't found.
        """
        index = self._get_index(key)
        bucket = self.buckets[index]

        for i, (existing_key, value) in enumerate(bucket):
            if existing_key == key.lower():
                bucket.pop(i)   # remove from the list
                self.count -= 1
                return True     # deletion successful

        return False  # key not found

    def search_by_color(self, color):
        """
        Searches ALL outfits and returns a list of outfits
        that match the given color.

        NOTE: This one cannot use the hash trick because we are
        searching by color (not the key). So it loops through
        every bucket. Still useful — the hash map handles name lookups.
        """
        results = []
        for bucket in self.buckets:
            for key, value in bucket:
                # Case-insensitive comparison
                if value.get("color", "").lower() == color.lower():
                    results.append(value)
        return results

    def get_all(self):
        """
        Returns a list of ALL outfit dictionaries stored in the map.
        Used to display all outfits on the frontend.
        """
        all_outfits = []
        for bucket in self.buckets:
            for key, value in bucket:
                all_outfits.append(value)
        return all_outfits

    def get_by_category(self, category):
        """
        Returns all outfits that belong to a specific category.
        category is either "eastern" or "western".
        """
        results = []
        for bucket in self.buckets:
            for key, value in bucket:
                if value.get("category", "").lower() == category.lower():
                    results.append(value)
        return results
    