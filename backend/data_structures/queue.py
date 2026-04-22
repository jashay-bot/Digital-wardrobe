# ============================================================
# queue.py
# A Queue built from scratch using a Python list as storage.
# Used for the weekly outfit planner — plan 7 days ahead.
# Rule: FIFO — First In, First Out
# ============================================================


class OutfitQueue:
    """
    A Queue that holds the weekly outfit plan.
    Outfits are planned at the back and used from the front.
    Monday's outfit is at the front, Sunday's at the back.
    Max 7 items — one per day of the week.
    """

    def __init__(self, max_size=7):
        """
        Creates an empty queue.
        max_size = 7 because we plan one week at a time.
        """
        self.items = []          # internal list holding planned outfits
        self.max_size = max_size # one outfit per day, 7 days max

    def enqueue(self, outfit):
        """
        Adds a new outfit to the BACK of the queue (plan a future day).
        outfit → dictionary with outfit details + a 'day' key
                 e.g. { name: "Blue Kurta", day: "Monday", ... }

        Returns False if the queue is already full (7 days planned).
        """
        if len(self.items) >= self.max_size:
            return False  # queue is full — 7 days already planned

        self.items.append(outfit)  # add to the back
        return True

    def dequeue(self):
        """
        Removes and returns the outfit at the FRONT of the queue.
        This is called when today's outfit has been worn.
        Returns None if the queue is empty.
        """
        if self.is_empty():
            return None
        return self.items.pop(0)  # remove from the front (index 0)

    def peek(self):
        """
        Returns the next outfit (front of queue) WITHOUT removing it.
        Used to display "what am I wearing tomorrow".
        Returns None if the queue is empty.
        """
        if self.is_empty():
            return None
        return self.items[0]  # just look, don't remove

    def is_empty(self):
        """
        Returns True if no outfits are planned, False otherwise.
        """
        return len(self.items) == 0

    def is_full(self):
        """
        Returns True if all 7 days are planned.
        """
        return len(self.items) >= self.max_size

    def size(self):
        """
        Returns how many days are currently planned.
        """
        return len(self.items)

    def get_all(self):
        """
        Returns the full weekly plan as a list.
        Index 0 = next day (front), index 6 = furthest day (back).
        Used by the frontend to display the weekly planner.
        """
        return list(self.items)  # return a copy so original is safe

    def clear(self):
        """
        Clears the entire weekly plan.
        Called when the user wants to start the week fresh.
        """
        self.items = []
        