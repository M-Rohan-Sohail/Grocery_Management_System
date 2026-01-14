import json
import os
from inventory import check_stock, is_low_stock

# =========================
# COMPLETE GROCERY MANAGEMENT SYSTEM (FIXED)
# =========================
PRICE_TABLE = {

    # =========================
    # FOOD GRAINS & STAPLES (per KG)
    # =========================

    "Basmati Rice": 350,
    "Sella Rice": 280,
    "Brown Rice": 400,

    "Wheat Atta": 180,
    "Maida": 200,
    "Makai Atta": 220,
    "Jao Atta": 210,

    "Daal Mash": 520,
    "Moong Daal": 480,
    "Masoor Daal": 450,
    "Chana Daal": 430,

    "White Sugar": 170,
    "Brown Sugar": 190,

    "Table Salt": 60,
    "Black Salt": 80,

    # =========================
    # COOKING ESSENTIALS (per KG)
    # =========================

    "Cooking Oil": 520,
    "Ghee / Butter": 750,

    "Garam Masala": 1200,
    "Biryani Masala": 1300,
    "Chaat Masala": 1100,
    "Karahi Masala": 1250,
    "Nihari Masala": 1400,

    "Ketchup": 260,
    "Mayonnaise": 320,
    "Chilli Garlic": 300,
    "Chicken Spread": 420,

    # =========================
    # DAIRY PRODUCTS
    # =========================

    "Milk": 180,
    "Yogurt": 200,
    "Cheese": 950,
    "Cream": 700,
    "Eggs": 420,          # per dozen

    # =========================
    # FRUITS
    # =========================

    "Apples": 250,
    "Bananas (Dozen)": 180,
    "Oranges": 200,
    "Mangoes": 300,
    "Seasonal Fruits": 220,

    # =========================
    # VEGETABLES
    # =========================

    "Potatoes": 80,
    "Onions": 120,
    "Tomatoes": 140,
    "Green Vegetables": 160,

    # =========================
    # SNACKS & BEVERAGES (per unit)
    # =========================

# Optional / fallback only
    "Biscuits": 0,
    "Chips": 0,
    "Juices": 0,
    "Soft Drinks": 0,

    # =========================
    # FROZEN & PACKAGED FOODS (per piece)
    # =========================

    "Peas": 90,
    "Carrots": 70,
    "Corn": 85,
    "Beans": 95,
    "Broccoli": 160,
    "Spinach": 60,

    "Chicken Nuggets": 75,
    "Parathas": 60,
    "Samosas": 50,
    "Koftas": 85,
    "Shami Kebabs": 90,
    "Momos": 70,

    # =========================
    # HOUSEHOLD & CLEANING ITEMS (per pack/item)
    # =========================

    "Detergent": 250,
    "Soap": 120,
    "Dishwash Liquid": 180,
    "Floor Cleaner": 300,

    # =========================
    # PERSONAL CARE (per pack/item)
    # =========================

    "Shampoo": 450,
    "Toothpaste": 220,
    "Toothbrush": 150,
    "Body Wash": 380,

    # =========================
    # BABY & HEALTH CARE
    # =========================

    # Diapers (per pack)
    "Diapers Size S": 1100,
    "Diapers Size M": 1200,
    "Diapers Size L": 1300,
    "Diapers Size XL": 1400,

    # Common Medicines (per strip / bottle)
    "Panadol": 150,
    "Calpol": 170,
    "Brufen": 220,
    "Disprin": 90,
    "Augmentin": 480,
    "ORS": 60,

    # Baby & Sanitary Care Items
    "Baby Wipes": 350,
    "Baby Powder": 420,
    "Diaper Rash Cream": 520,
    "Sanitary Pads": 380
}

#___________________________________________________________________________
CATEGORY_TAX = {
    "Food Grains & Staples": 1.02,      # 2% tax
    "Cooking Essentials": 1.05,          # 5% tax
    "Dairy Products": 1.03,              # 3% tax
    "Fruits": 1.01,                      # 1% tax
    "Vegetables": 1.01,                  # 1% tax
    "Snacks & Beverages": 1.08,           # 8% tax
    "Frozen & Packaged Foods": 1.07,      # 7% tax
    "Household & Cleaning Items": 1.06,  # 6% tax
    "Personal Care": 1.06,               # 6% tax
    "Baby & Health Care": 1.04           # 4% tax
}
#___________________________________________________________________________
class Store:
    cart = []
    grand_total = 0.0


class Product:
    def __init__(self, category, subcategory, brand, quantity):
        self.category = category
        self.subcategory = subcategory
        self.brand = brand
        self.quantity = float(quantity)

        # ---------- INVENTORY CHECK ----------
        if not check_stock(self.subcategory, self.quantity):
            return

        if is_low_stock(self.subcategory):
            print(f"⚠ WARNING: {self.subcategory} stock is almost finished")

        # ---------- PRICE CALCULATION ----------
        price = PRICE_TABLE.get(self.subcategory, 0)
        tax = CATEGORY_TAX.get(self.category, 1)

        self.total = (self.quantity * price) * tax

        # ---------- ADD TO CART ----------
        Store.cart.append({
            "Category": self.category,
            "SubCategory": self.subcategory,
            "Brand": self.brand,
            "Quantity": self.quantity,
            "Unit Price": price,
            "Tax Rate": tax,
            "Total": self.total
        })


def kg_quantity():
    print("1. 3 KG\n2. 5 KG\n3. 10 KG\n4. Manual")
    ch = int(input("Select: "))
    if ch == 1: return 3
    if ch == 2: return 5
    if ch == 3: return 10
    return float(input("Enter KG: "))


def dozen_quantity():
    print("1. 1 Dozen\n2. 2 Dozen\n3. Manual")
    ch = int(input("Select: "))
    if ch == 1: return 1
    if ch == 2: return 2
    return float(input("Enter Dozens: "))


def pack_quantity():
    print("1. Pack of 3\n2. Pack of 5\n3. Pack of 7\n4. Manual")
    ch = int(input("Select: "))
    if ch == 1: return 3
    if ch == 2: return 5
    if ch == 3: return 7
    return int(input("Enter quantity: "))


def frozen_packet_quantity():
    print("1. 6 Pieces\n2. 12 Pieces\n3. 18 Pieces")
    ch = int(input("Select packet size: "))
    pieces = 6 if ch == 1 else 12 if ch == 2 else 18
    packets = int(input("How many packets?: "))
    return pieces * packets


def show_cart():
    print("\n========== CART ==========")
    for item in Store.cart:
        print(item)
    print("===========================")
    
def print_numbered_list(items):
    for i, item in enumerate(items, 1):
        print(f"{i}. {item}")
    print("0. Back")
    
def print_bill():
    if not Store.cart:
        print("\nCart is empty. Nothing to print.\n")
        return

    customer = input("\nEnter Customer Name: ").strip()
    print("\n" + "=" * 55)
    print(f"{'GROCERY STORE BILL':^55}")
    print("=" * 55)
    print(f"Customer Name: {customer}")
    print("-" * 55)

    grand_total = 0

    print(f"{'Item':20} {'Qty':>5} {'Price':>8} {'Total':>10}")
    print("-" * 55)

    for item in Store.cart:
        name = item["SubCategory"]
        qty = item["Quantity"]
        price = item["Unit Price"]
        total = item["Total"]

        grand_total += total

        print(f"{name[:20]:20} {qty:>5} {price:>8.2f} {total:>10.2f}")

    print("-" * 55)
    print(f"{'GRAND TOTAL':>43} : {grand_total:.2f}")
    print("=" * 55 + "\n")


def adjust_quantity():
    if not Store.cart:
        print("\nCart is empty.\n")
        return

    while True:
        print("\n--- Adjust Cart Items ---")
        for i, item in enumerate(Store.cart, 1):
            print(f"{i}. {item['SubCategory']} | Qty: {item['Quantity']}")

        print("0. Back")
        choice = int(input("Select item: "))

        if choice == 0:
            break

        if choice < 1 or choice > len(Store.cart):
            print("Invalid selection.")
            continue

        selected = Store.cart[choice - 1]
        new_qty = float(input("Enter new quantity (0 to remove): "))

        if new_qty == 0:
            removed_item = Store.cart.pop(choice - 1)
            print(f"{removed_item['SubCategory']} removed from cart.\n")
        else:
            price = selected["Unit Price"]
            tax = selected["Tax Rate"]
            selected["Quantity"] = new_qty
            selected["Total"] = (new_qty * price) * tax
            print("Quantity updated successfully.\n")


def save_bill():
    if not Store.cart:
        print("\nCart is empty. Nothing to save.\n")
        return

    bill_id = input("Enter Bill ID (unique): ").strip()
    customer = input("Enter Customer Name: ").strip()

    filename = f"bill_{bill_id}.json"

    if os.path.exists(filename):
        print("Bill ID already exists! Use a different ID.\n")
        return

    grand_total = sum(item["Total"] for item in Store.cart)

    bill_data = {
        "Bill ID": bill_id,
        "Customer Name": customer,
        "Grand Total": grand_total,
        "Items": Store.cart
    }

    with open(filename, "w") as f:
        json.dump(bill_data, f, indent=4)

    print(f"\nBill saved successfully as {filename}\n")


def load_bill():
    bill_id = input("Enter Bill ID to load: ").strip()
    filename = f"bill_{bill_id}.json"

    if not os.path.exists(filename):
        print("Bill not found!\n")
        return

    with open(filename, "r") as f:
        bill_data = json.load(f)

    print("\n" + "=" * 55)
    print(f"{'GROCERY STORE BILL':^55}")
    print("=" * 55)
    print(f"Bill ID       : {bill_data['Bill ID']}")
    print(f"Customer Name: {bill_data['Customer Name']}")
    print("-" * 55)

    print(f"{'Item':20} {'Qty':>5} {'Price':>8} {'Total':>10}")
    print("-" * 55)

    for item in bill_data["Items"]:
        print(
            f"{item['SubCategory'][:20]:20} "
            f"{item['Quantity']:>5} "
            f"{item['Unit Price']:>8.2f} "
            f"{item['Total']:>10.2f}"
        )

    print("-" * 55)
    print(f"{'GRAND TOTAL':>43} : {bill_data['Grand Total']:.2f}")
    print("=" * 55 + "\n")


def start_shopping():
    """
    Opens grocery menu and lets user add items.
    """
    main()   

def get_cart():
    return Store.cart


def get_total():
    return sum(item["Total"] for item in Store.cart)


def clear_cart():
    Store.cart.clear()




def main():
    while True:
        print("""
1. Food Grains & Staples
2. Cooking Essentials
3. Dairy Products
4. Fruits
5. Vegetables
6. Snacks & Beverages
7. Frozen & Packaged Foods
8. Household & Cleaning Items
9. Personal Care
10. Baby & Health Care
11. View Cart
12. Print Bill
13. Save Bill
14. Load Bill
15. Adjust Item Quantity
16. Exit


""")
        cat = int(input("Select Category: "))

        # =========================
        # 1. FOOD GRAINS & STAPLES
        # =========================
        if cat == 1:
            food_map = {
                "Rice": ["Basmati Rice", "Sella Rice", "Brown Rice"],
                "Wheat / Flour": ["Wheat Atta", "Maida", "Makai Atta", "Jao Atta"],
                "Pulses / Lentils": ["Daal Mash", "Moong Daal", "Masoor Daal", "Chana Daal"],
                "Sugar": ["White Sugar", "Brown Sugar"],
                "Salt": ["Table Salt", "Black Salt"]
            }

            while True:
                print("\n--- Food Grains & Staples ---")
                print_numbered_list(food_map.keys())
                c = int(input("Select: "))
                if c == 0:
                    break

                items = list(food_map.values())[c - 1]
                while True:
                    print_numbered_list(items)
                    i = int(input("Select subtype: "))
                    if i == 0:
                        break
                    qty = kg_quantity()
                    Product("Food Grains & Staples", items[i - 1], "None", qty)
                    print("Item Added!\n")

        # =========================
        # 2. COOKING ESSENTIALS
        # =========================
        elif cat == 2:
            cooking_map = {
                "Cooking Oil": ["Dalda", "Mezan", "Sufi", "Tullo", "Canolive"],
                "Ghee / Butter": ["Nurpur", "Olpers", "Dalda", "Sufi", "Kisan"],
                "Spices": ["Garam Masala", "Biryani Masala", "Chaat Masala", "Karahi Masala", "Nihari Masala"],
                "Sauces": ["Ketchup", "Mayonnaise", "Chilli Garlic", "Chicken Spread"]
            }

            while True:
                print("\n--- Cooking Essentials ---")
                print_numbered_list(cooking_map.keys())
                c = int(input("Select: "))
                if c == 0:
                    break

                key = list(cooking_map.keys())[c - 1]
                values = cooking_map[key]

                while True:
                    print_numbered_list(values)
                    v = int(input("Select: "))
                    if v == 0:
                        break
                    qty = kg_quantity()
                    Product("Cooking Essentials", key if key in PRICE_TABLE else values[v - 1],
                            values[v - 1] if key in ["Cooking Oil", "Ghee / Butter"] else "None",
                            qty)
                    print("Item Added!\n")

        # =========================
        # 3. DAIRY PRODUCTS
        # =========================
        elif cat == 3:
            items = ["Milk", "Yogurt", "Cheese", "Cream", "Eggs"]
            brands = ["Nestle", "Olpers", "Dayfresh", "Nurpur"]

            while True:
                print("\n--- Dairy Products ---")
                print_numbered_list(items)
                c = int(input("Select: "))
                if c == 0:
                    break

                item = items[c - 1]
                qty = dozen_quantity() if item == "Eggs" else kg_quantity()

                if item == "Eggs":
                    Product("Dairy Products", "Eggs", "None", qty)
                else:
                    while True:
                        print_numbered_list(brands)
                        b = int(input("Brand: "))
                        if b == 0:
                            break
                        Product("Dairy Products", item, brands[b - 1], qty)
                        print("Item Added!\n")

        # =========================
        # 4. FRUITS
        # =========================
        elif cat == 4:
            fruits = ["Apples", "Bananas (Dozen)", "Oranges", "Mangoes", "Seasonal Fruits"]
            while True:
                print("\n--- Fruits ---")
                print_numbered_list(fruits)
                c = int(input("Select: "))
                if c == 0:
                    break
                fruit = fruits[c - 1]
                qty = dozen_quantity() if "Dozen" in fruit else kg_quantity()
                Product("Fruits", fruit, "None", qty)
                print("Item Added!\n")

        # =========================
        # 5. VEGETABLES
        # =========================
        elif cat == 5:
            vegs = ["Potatoes", "Onions", "Tomatoes", "Green Vegetables"]
            while True:
                print("\n--- Vegetables ---")
                print_numbered_list(vegs)
                c = int(input("Select: "))
                if c == 0:
                    break
                qty = kg_quantity()
                Product("Vegetables", vegs[c - 1], "None", qty)
                print("Item Added!\n")

        # =========================
        # 6. SNACKS & BEVERAGES
        # =========================
        elif cat == 6:
            snacks = {
        "Biscuits": {
            "brands": ["Sooper", "Rio", "Prince", "Candy", "Gala", "Cafe"],
            "prices": [20, 40, 60, 80]
        },
        "Chips": {
            "brands": ["Lays", "Doritos", "Cheetos", "Oye Hoye", "Super Crisp"],
            "prices": [30, 60, 100]
        },
        "Juices": {
            "brands": ["Shezan", "Nestle", "Maza"],
            "prices": [60, 80]
        },
        "Soft Drinks": {
            "brands": ["Coca-Cola", "Pepsi", "7Up", "Sprite", "Mirinda"],
            "prices": [60, 90, 180, 210]
        }
    }

            while True:
                print("\n--- Snacks & Beverages ---")
                print_numbered_list(snacks.keys())
                c = int(input("Select Category: "))
                if c == 0:
                    break
                
                item = list(snacks.keys())[c - 1]
                brand_list = snacks[item]["brands"]
                price_list = snacks[item]["prices"]

                # ---------- Brand Selection ----------
                while True:
                    print("\nSelect Brand")
                    print_numbered_list(brand_list)
                    b = int(input("Brand: "))
                    if b == 0:
                        break
                    
                    brand = brand_list[b - 1]

                    # ---------- Packet Price Selection ----------
                    print("\nSelect Packet Price")
                    print_numbered_list(price_list)
                    p = int(input("Packet Price: "))
                    if p == 0:
                        continue
                    
                    unit_price = price_list[p - 1]   #  REAL PRICE
                    qty = int(input("Enter quantity: "))
                    tax = CATEGORY_TAX["Snacks & Beverages"]

                    total = (qty * unit_price) * tax

                    Store.cart.append({
                        "Category": "Snacks & Beverages",
                        "SubCategory": item,
                        "Brand": brand,
                        "Quantity": qty,
                        "Unit Price": unit_price,
                        "Tax Rate": tax,
                        "Total": total
                    })

                    print("Item Added Successfully!\n")



        # =========================
        # 7. FROZEN & PACKAGED
        # =========================
        elif cat == 7:
            frozen = {
                "Frozen Vegetables": ["Peas", "Carrots", "Corn", "Beans", "Broccoli", "Spinach"],
                "Ready-to-eat Meals": ["Chicken Nuggets", "Parathas", "Samosas", "Koftas", "Shami Kebabs", "Momos"]
            }

            while True:
                print("\n--- Frozen & Packaged Foods ---")
                print_numbered_list(frozen.keys())
                c = int(input("Select: "))
                if c == 0:
                    break

                items = list(frozen.values())[c - 1]
                while True:
                    print_numbered_list(items)
                    i = int(input("Select: "))
                    if i == 0:
                        break
                    qty = frozen_packet_quantity()
                    Product("Frozen & Packaged Foods", items[i - 1], "None", qty)
                    print("Item Added!\n")

        # =========================
        # 8. HOUSEHOLD ITEMS
        # =========================
        elif cat == 8:
            items = ["Detergent", "Soap", "Dishwash Liquid", "Floor Cleaner"]
            brands = ["Surf Excel", "Ariel", "Lifeboy"]

            while True:
                print("\n--- Household & Cleaning Items ---")
                print_numbered_list(items)
                c = int(input("Select: "))
                if c == 0:
                    break

                while True:
                    print_numbered_list(brands)
                    b = int(input("Brand: "))
                    if b == 0:
                        break
                    qty = pack_quantity()
                    Product("Household & Cleaning Items", items[c - 1], brands[b - 1], qty)
                    print("Item Added!\n")

        # =========================
        # 9. PERSONAL CARE
        # =========================
        elif cat == 9:
            items = ["Shampoo", "Toothpaste", "Toothbrush", "Body Wash"]
            brands = ["Dove", "Pantene", "Colgate"]

            while True:
                print("\n--- Personal Care ---")
                print_numbered_list(items)
                c = int(input("Select: "))
                if c == 0:
                    break

                while True:
                    print_numbered_list(brands)
                    b = int(input("Brand: "))
                    if b == 0:
                        break
                    qty = pack_quantity()
                    Product("Personal Care", items[c - 1], brands[b - 1], qty)
                    print("Item Added!\n")

        # =========================
        # 10. BABY & HEALTH CARE
        # =========================
        elif cat == 10:
            baby_map = {
        "Diapers": {
            "brands": ["Pampers", "Molfix", "Huggies"],
            "sizes": ["S", "M", "L", "XL"]
        },
        "Medicines": [
            "Panadol",
            "Calpol",
            "Brufen",
            "Disprin",
            "Augmentin",
            "ORS"
        ],
        "Sanitary / Baby Care Items": {
            "Baby Wipes": ["Johnson & Johnson", "Pampers", "Molfix"],
            "Baby Powder": ["Johnson & Johnson", "Cussons"],
            "Diaper Rash Cream": ["Sudocrem", "Desitin"],
            "Sanitary Pads": ["Always", "Whisper", "Stayfree"]
        }
    }

            while True:
                print("\n--- Baby & Health Care ---")
                print_numbered_list(baby_map.keys())
                c = int(input("Select: "))
                if c == 0:
                    break
                
                selected = list(baby_map.keys())[c - 1]

                # ---------- DIAPERS ----------
                if selected == "Diapers":
                    while True:
                        print("\nSelect Brand")
                        print_numbered_list(baby_map["Diapers"]["brands"])
                        b = int(input("Brand: "))
                        if b == 0:
                            break
                        
                        brand = baby_map["Diapers"]["brands"][b - 1]

                        print("\nSelect Size")
                        print_numbered_list(baby_map["Diapers"]["sizes"])
                        s = int(input("Size: "))
                        if s == 0:
                            continue
                        
                        size = baby_map["Diapers"]["sizes"][s - 1]
                        qty = pack_quantity()

                        Product("Baby & Health Care", f"Diapers Size {size}", brand, qty)
                        print("Item Added!\n")

                # ---------- MEDICINES ----------
                elif selected == "Medicines":
                    while True:
                        print("\nCommon Medicines")
                        print_numbered_list(baby_map["Medicines"])
                        m = int(input("Select Medicine: "))
                        if m == 0:
                            break
                        
                        medicine = baby_map["Medicines"][m - 1]
                        qty = int(input("Enter quantity: "))

                        Product("Baby & Health Care", medicine, "Medicine", qty)
                        print("Item Added!\n")

                # ---------- SANITARY / BABY CARE ----------
                else:
                    items = list(baby_map["Sanitary / Baby Care Items"].keys())

                    while True:
                        print("\nSelect Item")
                        print_numbered_list(items)
                        i = int(input("Item: "))
                        if i == 0:
                            break
                        
                        item_name = items[i - 1]
                        brands = baby_map["Sanitary / Baby Care Items"][item_name]

                        while True:
                            print("\nSelect Brand")
                            print_numbered_list(brands)
                            b = int(input("Brand: "))
                            if b == 0:
                                break
                            
                            qty = pack_quantity()
                            Product("Baby & Health Care", item_name, brands[b - 1], qty)
                            print("Item Added!\n")

        
        elif cat == 11:
            show_cart()
        
        elif cat == 12:
            print_bill()
        
        elif cat == 13:
            save_bill()
        
        elif cat == 14:
            load_bill()
        
        elif cat == 15:
            adjust_quantity()
        
        elif cat == 16:
            break
        
        
if __name__ == "__main__":
    main()
