
from flask import Flask, jsonify, request, send_from_directory
import os, json, time
from datetime import datetime

app = Flask(__name__)
BASE = os.path.dirname(__file__)
FILE = os.path.join(BASE, "orders.json")
MENU_FILE = os.path.join(BASE, "menu.json")

if os.path.exists(FILE):
    with open(FILE) as f:
        orders = json.load(f)
else:
    orders = []

default_menu = [
    {"name": "Masala Dosa", "price": 120, "emoji": "🥞", "type": "veg"},
    {"name": "Idli", "price": 60, "emoji": "🍽️", "type": "veg"},
    {"name": "Chicken Biryani", "price": 180, "emoji": "🍗", "type": "nonveg"},
    {"name": "Pizza", "price": 250, "emoji": "🍕", "type": "veg"},
    {"name": "Burger", "price": 150, "emoji": "🍔", "type": "nonveg"},
    {"name": "Noodles", "price": 140, "emoji": "🍜", "type": "veg"},
    {"name": "Fried Rice", "price": 160, "emoji": "🍚", "type": "veg"},
    {"name": "Orange Juice", "price": 80, "emoji": "🧃", "type": "veg"}
]

if os.path.exists(MENU_FILE):
    with open(MENU_FILE) as f:
        menu = json.load(f)
else:
    menu = default_menu

next_id = max([o["id"] for o in orders], default=0) + 1

def save():
    with open(FILE, "w") as f:
        json.dump(orders, f)

def save_menu():
    with open(MENU_FILE, "w") as f:
        json.dump(menu, f)

@app.route("/")
def home():
    return send_from_directory(BASE, "index.html")

@app.route("/api/menu", methods=["GET"])
def get_menu():
    return jsonify(menu)

@app.route("/api/menu", methods=["POST"])
def add_food():
    data = request.get_json()
    food = {
        "name": data["name"],
        "price": int(data["price"]),
        "emoji": data.get("emoji", "🍽️"),
        "type": data.get("type", "veg")
    }
    menu.append(food)
    save_menu()
    return jsonify(food), 201

@app.route("/api/menu/<name>", methods=["DELETE"])
def delete_food(name):
    global menu
    menu = [f for f in menu if f["name"] != name]
    save_menu()
    return jsonify({"deleted": name})

@app.route("/api/orders", methods=["GET"])
def get_orders():
    return jsonify(orders)

@app.route("/api/orders", methods=["POST"])
def create_order():
    global next_id
    data = request.get_json()
    order = {
        "id": next_id,
        "total": data["total"],
        "items": data.get("items", ""),
        "name": data.get("name", ""),
        "phone": data.get("phone", ""),
        "address": data.get("address", ""),
        "payment": data.get("payment", "Cash"),
        "time": datetime.now().strftime("%I:%M %p"),
        "placed_at": int(time.time()),
        "rating": 0,
        "status": "PLACED"
    }
    orders.append(order)
    next_id += 1
    save()
    return jsonify(order), 201

@app.route("/api/orders/<int:order_id>", methods=["PATCH"])
def update_order(order_id):
    data = request.get_json()
    for order in orders:
        if order["id"] == order_id:
            if "status" in data:
                order["status"] = data["status"]
            if "rating" in data:
                order["rating"] = data["rating"]
            save()
            return jsonify(order)
    return jsonify({"error": "not found"}), 404

if __name__ == "__main__":
    app.run(debug=True)