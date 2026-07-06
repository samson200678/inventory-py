from api_service import fetch_from_openfoodfacts
from flask import Flask, request, jsonify
from flask_cors import CORS
import requests

app = Flask(__name__)
CORS(app)

inventory = [
    {
        "id": 1,
        "product_name": "Organic Almond Milk",
        "brands": "Silk",
        "barcode": "0025293004252",
        "ingredients": "Filtered water, almonds, cane sugar",
        "category": "Beverages",
        "price": 3.99,
        "stock": 50
    },
    {
        "id": 2,
        "product_name": "Whole Grain Bread",
        "brands": "Nature's Own",
        "barcode": "0072250007719",
        "ingredients": "Whole wheat flour, water, yeast",
        "category": "Bakery",
        "price": 2.49,
        "stock": 30
    },
    {
        "id": 3,
        "product_name": "Greek Yogurt",
        "brands": "Chobani",
        "barcode": "0818290001005",
        "ingredients": "Cultured nonfat milk, evaporated cane juice",
        "category": "Dairy",
        "price": 1.99,
        "stock": 75
    },
]
next_id = 4


@app.route("/inventory", methods=["GET"])
def get_inventory():
    return jsonify(inventory), 200


@app.route("/inventory/<int:id>", methods=["GET"])
def get_item(id):
    item = next((i for i in inventory if i["id"] == id), None)
    if not item:
        return jsonify({"error": "Item not found"}), 404
    return jsonify(item), 200


@app.route("/inventory", methods=["POST"])
def add_item():
    global next_id
    data = request.get_json()

    if not data.get("product_name"):
        return jsonify({"error": "Product name is required"}), 400

    new_item = {
        "id": next_id,
        "product_name": data.get("product_name"),
        "brands": data.get("brands", "Unknown"),
        "barcode": data.get("barcode", ""),
        "ingredients": data.get("ingredients", ""),
        "category": data.get("category", "General"),
        "price": data.get("price", 0.0),
        "stock": data.get("stock", 0),
    }
    inventory.append(new_item)
    next_id += 1
    return jsonify(new_item), 201


@app.route("/inventory/<int:id>", methods=["PATCH"])
def update_item(id):
    item = next((i for i in inventory if i["id"] == id), None)
    if not item:
        return jsonify({"error": "Item not found"}), 404

    data = request.get_json()
    item.update(data)
    return jsonify(item), 200


@app.route("/inventory/<int:id>", methods=["DELETE"])
def delete_item(id):
    item = next((i for i in inventory if i["id"] == id), None)
    if not item:
        return jsonify({"error": "Item not found"}), 404

    inventory.remove(item)
    return jsonify({"message": "Item deleted"}), 200

# ── Search OpenFoodFacts by barcode ───────────────────────────
@app.route("/search/<barcode>", methods=["GET"])
def search_product(barcode):
    result = fetch_from_openfoodfacts(barcode)
    if result:
        return jsonify(result), 200
    return jsonify({"error": "Product not found"}), 404

if __name__ == "__main__":
    app.run(debug=True)