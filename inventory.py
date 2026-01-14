import json
import os

INVENTORY_FILE = "inventory.json"

CATEGORY_ITEMS = {
    "Food Grains & Staples": ["Wheat Atta", "Rice"],
    "Vegetables": ["Potatoes"],
    "Dairy Products": ["Eggs"],
    "Snacks & Beverages": ["Biscuits", "Chips"],
    "Baby & Health Care": ["Diapers"]
}


DEFAULT_STOCK = {
    # KG ITEMS
    "Wheat Atta": {"quantity": 100, "unit": "kg"},
    "Rice": {"quantity": 120, "unit": "kg"},
    "Potatoes": {"quantity": 80, "unit": "kg"},

    # EGGS
    "Eggs": {"quantity": 30, "unit": "dozen"},

    # PACK ITEMS
    "Biscuits": {"quantity": 50, "unit": "pack"},
    "Chips": {"quantity": 40, "unit": "pack"},
    "Diapers": {"quantity": 25, "unit": "pack"}
}

LOW_STOCK_LIMIT = {
    "kg": 30,
    "dozen": 10,
    "pack": 10
}

# -----------------------------
# LOAD / SAVE
# -----------------------------
def load_inventory():
    if not os.path.exists(INVENTORY_FILE):
        save_inventory(DEFAULT_STOCK)
    with open(INVENTORY_FILE, "r") as f:
        return json.load(f)


def save_inventory(data):
    with open(INVENTORY_FILE, "w") as f:
        json.dump(data, f, indent=4)


# -----------------------------
# SIMPLE GETTERS
# -----------------------------
def get_stock(item):
    inventory = load_inventory()
    return inventory.get(item, {}).get("quantity", 0)


def is_low_stock(item):
    inventory = load_inventory()

    if item not in inventory:
        return False

    qty = inventory[item]["quantity"]
    unit = inventory[item]["unit"]
    limit = LOW_STOCK_LIMIT.get(unit, 10)

    return qty <= limit


# -----------------------------
# CHECK STOCK (USER SIDE)
# -----------------------------
def check_stock(item, required_qty):
    inventory = load_inventory()

    if item not in inventory:
        print(f"⚠ {item} not managed in inventory")
        return False

    available = inventory[item]["quantity"]
    unit = inventory[item]["unit"]

    if available <= 0:
        print(f"❌ {item} is OUT OF STOCK")
        return False

    limit = LOW_STOCK_LIMIT.get(unit, 10)
    if available <= limit:
        print(f"⚠ WARNING: {item} stock LOW ({available} {unit} left)")

    if required_qty > available:
        print(f"❌ Only {available} available — cannot add {required_qty}")
        return False

    return True


# -----------------------------
# DEDUCT STOCK (AFTER ORDER)
# -----------------------------
def deduct_stock(item, qty):
    inventory = load_inventory()

    if item not in inventory:
        return

    inventory[item]["quantity"] -= qty

    if inventory[item]["quantity"] < 0:
        inventory[item]["quantity"] = 0

    save_inventory(inventory)

def update_stock_by_category(category, qty):
    inventory = load_inventory()

    if category not in CATEGORY_ITEMS:
        print("❌ Category not found")
        return

    for item in CATEGORY_ITEMS[category]:
        if item in inventory:
            inventory[item]["quantity"] += qty

    save_inventory(inventory)
    print(f"✔ Stock updated for category: {category}")

# -----------------------------
# SELLER: ADD / UPDATE STOCK
# -----------------------------
def add_stock_seller():
    print("\n--- CATEGORY WISE INVENTORY UPDATE ---")

    categories = list(CATEGORY_ITEMS.keys())

    for i, cat in enumerate(categories, 1):
        print(f"{i}. {cat}")

    try:
        choice = int(input("Select category: "))
        category = categories[choice - 1]
    except (ValueError, IndexError):
        print("Invalid selection")
        return

    try:
        qty = int(input("Add quantity to ALL items in this category: "))
    except ValueError:
        print("Invalid quantity")
        return

    update_stock_by_category(category, qty)
