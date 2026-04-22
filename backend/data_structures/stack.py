# ============================================================
# stack.py
# A Stack built from scratch using a Python list as storage.
# Used to track recently worn outfits — last worn = top.
# Rule: LIFO — Last In, First Out
# ============================================================


class Stack:
    """
    A Stack that stores recently worn outfits.
    Think of it as a pile of plates — you always
    add and remove from the top only.
    """

    def __init__(self, max_size=10):
        """
        Creates an empty stack.
        max_size = maximum number of outfits to remember.
        We default to 10 — no point storing 100 worn outfits.
        """
        self.items = []          # internal list that holds the outfits
        self.max_size = max_size # limit so it doesn't grow forever

    def push(self, outfit):
        """
        Adds a newly worn outfit to the TOP of the stack.
        outfit → a dictionary with outfit details

        If the stack is already at max size, we remove the
        oldest outfit (bottom) before adding the new one.
        This keeps only the most recent outfits.
        """
        # If we've hit the limit, remove the oldest (first item)
        if len(self.items) >= self.max_size:
            self.items.pop(0)  # remove from the bottom (oldest)

        self.items.append(outfit)  # add to the top (end of list)

    def pop(self):
        """
        Removes and returns the most recently worn outfit (top).
        Returns None if the stack is empty.
        """
        if self.is_empty():
            return None
        return self.items.pop()  # removes and returns the last item

    def peek(self):
        """
        Returns the most recently worn outfit WITHOUT removing it.
        Like looking at the top plate without picking it up.
        Returns None if the stack is empty.
        """
        if self.is_empty():
            return None
        return self.items[-1]  # -1 means the last item in the list

    def is_empty(self):
        """
        Returns True if no outfits are in the stack, False otherwise.
        """
        return len(self.items) == 0

    def size(self):
        """
        Returns how many outfits are currently in the stack.
        """
        return len(self.items)

    def get_recent(self, count=5):
        """
        Returns the most recent outfits as a list.
        count = how many to return (default 5)
        We reverse the list so index 0 = most recent.
        """
        # self.items[-count:] gives last 'count' items
        # [::-1] reverses so newest is first
        return self.items[-count:][::-1]

    def get_all(self):
        """
        Returns all worn outfits, newest first.
        Used by the frontend to display the recently worn list.
        """
        return self.items[::-1]  # reversed copy, newest first
    