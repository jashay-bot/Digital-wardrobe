# ============================================================
# app.py
# The Flask REST API — the bridge between Python and React.
# React sends HTTP requests here, we process them using our
# data structures and send back JSON responses.
# ============================================================

from flask import Flask, request, jsonify
from flask_cors import CORS
import json
import os

# Import all our custom data structures
from data_structures.hash_map import HashMap
from data_structures.stack    import Stack
from data_structures.queue    import OutfitQueue
from algorithms.sorting       import sort_outfits

# ── App setup ──
app = Flask(__name__)
CORS(app)  # allow React (on a different port) to talk to this server

# ── In-memory storage (our data structures) ──
wardrobe = HashMap()      # stores all outfits
recently_worn = Stack()   # tracks recently worn outfits
weekly_plan = OutfitQueue()  # weekly outfit planner

# ── JSON file path for persistence ──
DATA_FILE = os.path.join(os.path.dirname(__file__), "data.json")


# ─────────────────────────────────────────
#  HELPER FUNCTIONS
# ─────────────────────────────────────────

def save_to_file():
    """
    Saves current wardrobe + recently worn + weekly plan
    to data.json so data persists after server restart.
    """
    data = {
        "outfits":      wardrobe.get_all(),
        "recently_worn": recently_worn.get_all(),
        "weekly_plan":  weekly_plan.get_all()
    }
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=2)


def load_from_file():
    """
    Loads saved data from data.json into our data structures
    when the server starts up.
    """
    if not os.path.exists(DATA_FILE):
        return  # no file yet — start fresh

    with open(DATA_FILE, "r") as f:
        data = json.load(f)

    # Re-insert outfits into the hash map
    for outfit in data.get("outfits", []):
        wardrobe.insert(outfit["name"], outfit)

    # Re-push recently worn into the stack
    for outfit in reversed(data.get("recently_worn", [])):
        recently_worn.push(outfit)

    # Re-enqueue weekly plan into the queue
    for outfit in data.get("weekly_plan", []):
        weekly_plan.enqueue(outfit)


# Load saved data when server starts
load_from_file()


# ─────────────────────────────────────────
#  OUTFIT ROUTES
# ─────────────────────────────────────────

@app.route("/outfits", methods=["GET"])
def get_outfits():
    """
    GET /outfits
    Returns all outfits from the hash map.
    Optional query params:
      ?category=eastern  → filter by category
      ?sort_by=name      → sort field
      ?algorithm=merge   → which sort to use
    """
    category  = request.args.get("category")   # e.g. "eastern"
    sort_by   = request.args.get("sort_by")    # e.g. "name"
    algorithm = request.args.get("algorithm", "bubble")

    # Get outfits — filtered or all
    if category:
        outfits = wardrobe.get_by_category(category)
    else:
        outfits = wardrobe.get_all()

    # Sort if requested
    if sort_by:
        outfits = sort_outfits(outfits, sort_by, algorithm)

    return jsonify({"outfits": outfits, "count": len(outfits)})


@app.route("/outfits/<name>", methods=["GET"])
def get_outfit(name):
    """
    GET /outfits/<name>
    Returns a single outfit by name.
    Example: GET /outfits/Blue Kurta
    """
    outfit = wardrobe.get(name)
    if outfit is None:
        return jsonify({"error": "Outfit not found"}), 404
    return jsonify(outfit)


@app.route("/outfits", methods=["POST"])
def add_outfit():
    """
    POST /outfits
    Adds a new outfit. React sends a JSON body like:
    {
      "name": "Blue Kurta",
      "category": "eastern",
      "color": "blue",
      "season": "summer",
      "occasion": "casual",
      "image_url": "https://..."
    }
    """
    data = request.get_json()

    # Validate required fields
    required = ["name", "category", "color", "season", "occasion"]
    for field in required:
        if field not in data or data[field].strip() == "":
            return jsonify({"error": f"'{field}' is required"}), 400

    # Set a default image if none provided
    if not data.get("image_url"):
        data["image_url"] = "https://via.placeholder.com/200"

    # Insert into hash map
    wardrobe.insert(data["name"], data)
    save_to_file()

    return jsonify({"message": "Outfit added", "outfit": data}), 201


@app.route("/outfits/<name>", methods=["DELETE"])
def delete_outfit(name):
    """
    DELETE /outfits/<name>
    Deletes an outfit by name.
    """
    deleted = wardrobe.delete(name)
    if not deleted:
        return jsonify({"error": "Outfit not found"}), 404

    save_to_file()
    return jsonify({"message": f"'{name}' deleted successfully"})


@app.route("/outfits/search", methods=["GET"])
def search_outfits():
    """
    GET /outfits/search?q=blue&field=color
    Searches outfits by name or color.
    field → "name" or "color"
    """
    query = request.args.get("q", "").strip()
    field = request.args.get("field", "name")

    if not query:
        return jsonify({"error": "Search query is required"}), 400

    if field == "color":
        results = wardrobe.search_by_color(query)
    else:
        # Search by name — use hash map's instant get
        result = wardrobe.get(query)
        results = [result] if result else []

    return jsonify({"results": results, "count": len(results)})


# ─────────────────────────────────────────
#  RECENTLY WORN ROUTES (Stack)
# ─────────────────────────────────────────

@app.route("/worn", methods=["GET"])
def get_recently_worn():
    """
    GET /worn
    Returns the 5 most recently worn outfits from the stack.
    """
    recent = recently_worn.get_recent(5)
    return jsonify({"recently_worn": recent})


@app.route("/worn", methods=["POST"])
def mark_as_worn():
    """
    POST /worn
    Marks an outfit as worn today — pushes it onto the stack.
    Body: { "name": "Blue Kurta" }
    """
    data   = request.get_json()
    name   = data.get("name")
    outfit = wardrobe.get(name)

    if outfit is None:
        return jsonify({"error": "Outfit not found"}), 404

    recently_worn.push(outfit)
    save_to_file()
    return jsonify({"message": f"'{name}' marked as worn"})


# ─────────────────────────────────────────
#  WEEKLY PLANNER ROUTES (Queue)
# ─────────────────────────────────────────

@app.route("/planner", methods=["GET"])
def get_weekly_plan():
    """
    GET /planner
    Returns the full weekly outfit plan from the queue.
    """
    plan = weekly_plan.get_all()
    return jsonify({
        "plan": plan,
        "days_planned": weekly_plan.size(),
        "is_full": weekly_plan.is_full()
    })


@app.route("/planner", methods=["POST"])
def add_to_planner():
    """
    POST /planner
    Adds an outfit to the weekly plan queue.
    Body: { "name": "Blue Kurta", "day": "Monday" }
    """
    data   = request.get_json()
    name   = data.get("name")
    day    = data.get("day")
    outfit = wardrobe.get(name)

    if outfit is None:
        return jsonify({"error": "Outfit not found"}), 404

    # Add day info to the outfit copy
    plan_entry = dict(outfit)  # copy so we don't modify the original
    plan_entry["day"] = day

    added = weekly_plan.enqueue(plan_entry)
    if not added:
        return jsonify({"error": "Weekly plan is full (7 days)"}), 400

    save_to_file()
    return jsonify({"message": f"'{name}' added to {day}"})


@app.route("/planner/next", methods=["DELETE"])
def use_next_outfit():
    """
    DELETE /planner/next
    Removes and returns today's outfit from the front of the queue.
    Called when the user marks today's planned outfit as done.
    """
    outfit = weekly_plan.dequeue()
    if outfit is None:
        return jsonify({"error": "No outfits planned"}), 404

    save_to_file()
    return jsonify({"message": "Today's outfit removed", "outfit": outfit})


@app.route("/planner", methods=["DELETE"])
def clear_planner():
    """
    DELETE /planner
    Clears the entire weekly plan.
    """
    weekly_plan.clear()
    save_to_file()
    return jsonify({"message": "Weekly plan cleared"})


# ─────────────────────────────────────────
#  START THE SERVER
# ─────────────────────────────────────────

if __name__ == "__main__":
    app.run(debug=True, port=5000)
    