import json
import os
from inventory import (
    deduct_stock,
    add_stock_seller
)





PAYMENT_DIR = "payments"
WALLET_FILE = f"{PAYMENT_DIR}/wallets.json"
CARD_FILE = f"{PAYMENT_DIR}/cards.json"

os.makedirs(PAYMENT_DIR, exist_ok=True)

def load_data(file):
    if os.path.exists(file):
        with open(file, "r") as f:
            return json.load(f)
    return {}

def save_data(file, data):
    with open(file, "w") as f:
        json.dump(data, f, indent=4)


from EMS2 import (
    start_shopping,
    get_cart,
    get_total,
    clear_cart
)

# =========================
# PIN MANAGEMENT (SELLER)
# =========================
PIN_FILE = "pin.json"
DEFAULT_PIN = 0000


def load_pins():
    if os.path.exists(PIN_FILE):
        with open(PIN_FILE, "r") as f:
            return json.load(f)
    return [DEFAULT_PIN]


def save_pins(pins):
    with open(PIN_FILE, "w") as f:
        json.dump(pins, f)


# =========================
# VIEW ORDERS (SELLER)
# =========================
def view_all_orders():
    if not os.path.exists("orders"):
        print("No Orders Yet")
        return

    files = os.listdir("orders")
    if not files:
        print("No Orders Yet")
        return

    for file in files:
        with open(f"orders/{file}", "r") as f:
            data = json.load(f)

        print("\n===================================")
        print(f"Bill ID    : {data['bill_id']}")
        print(f"Customer   : {data['customer']}")
        print("-----------------------------------")

        print("Items:")
        for idx, item in enumerate(data.get("items", []), 1):
            print(
                f"{idx}. {item['SubCategory']} | "
                f"Brand: {item['Brand']} | "
                f"Qty: {item['Quantity']} | "
                f"Unit: {item['Unit Price']} | "
                f"Total: {item['Total']:.2f}"
            )

        print("-----------------------------------")
        print(f"Grand Total: {data['total']:.2f}")

        delivery = data.get("delivery", {})
        print("Delivery Status:")
        print(f"  Status    : {delivery.get('status', 'Placed')}")
        print(f"  Days Left : {delivery.get('days_left', 'N/A')}")

        print("===================================")


# =========================
# DELIVERY STATUS 
# =========================
def delivery_status_buyer():
    bill_id = input("Enter your Bill ID: ")

    path = f"orders/{bill_id}.json"
    if not os.path.exists(path):
        print("Order not found")
        return

    with open(path, "r") as f:
        data = json.load(f)

    delivery = data.get("delivery", {})

    print("\n----- DELIVERY STATUS -----")
    print(f"Bill ID     : {bill_id}")
    print(f"Customer    : {data['customer']}")
    print(f"Status      : {delivery.get('status', 'N/A')}")
    print(f"Days Left   : {delivery.get('days_left', 'N/A')}")
    print("----------------------------")

def update_delivery_status_seller():
    bill_id = input("Enter Bill ID to update: ")
    path = f"orders/{bill_id}.json"

    if not os.path.exists(path):
        print("Order not found")
        return

    with open(path, "r") as f:
        data = json.load(f)

    print("\nCurrent Status:")
    print(data.get("delivery", {}))

    print(
        "\nUpdate Options"
        "\n1. Change Status"
        "\n2. Change Days Left"
    )
    choice = int(input("Select: "))

    if "delivery" not in data:
        data["delivery"] = {"status": "Placed", "days_left": 5}

    if choice == 1:
        print("\n1. Placed\n2. Dispatched\n3. Out for Delivery\n4. Delivered")
        s = int(input("Select status: "))
        status_map = {
            1: "Placed",
            2: "Dispatched",
            3: "Out for Delivery",
            4: "Delivered"
        }
        data["delivery"]["status"] = status_map.get(s, "Placed")

    elif choice == 2:
        days = int(input("Enter new days left: "))
        data["delivery"]["days_left"] = days

    with open(path, "w") as f:
        json.dump(data, f, indent=4)

    print("Delivery status updated")



# =========================
# PAYMENT 
# =========================
def payment_options(bill_id):
    wallets = load_data(WALLET_FILE)
    cards = load_data(CARD_FILE)

    print("\n--- Payment Options ---")
    print("1. Cash on Delivery")
    print("2. E-Wallet")
    print("3. Debit / Credit Card")

    choice = input("Select Payment Method: ")

    # ----------------------------
    # 1. CASH ON DELIVERY
    # ----------------------------
    if choice == "1":
        print("Payment Method: Cash on Delivery")
        return {
            "method": "Cash on Delivery",
            "details": "Pay at delivery"
        }

    # ----------------------------
    # 2. E-WALLET
    # ----------------------------
    elif choice == "2":
        user_wallets = wallets.get(bill_id, [])

        if user_wallets:
            print("\nSaved Wallets:")
            for i, w in enumerate(user_wallets, 1):
                print(f"{i}. {w['provider']} | {w['number']}")

            print("0. Add New Wallet")
            ch = input("Select: ")

            if ch != "0":
                return {
                    "method": "E-Wallet",
                    "details": user_wallets[int(ch) - 1]
                }

        add = input("Add new wallet? (Y/N): ").lower()
        if add == "y":
            provider = input("Wallet Provider (JazzCash/EasyPaisa): ")
            number = input("Phone Number (11 digits): ")

            wallet = {
                "provider": provider,
                "number": number
            }

            wallets.setdefault(bill_id, []).append(wallet)
            save_data(WALLET_FILE, wallets)

            return {
                "method": "E-Wallet",
                "details": wallet
            }

        print("Continuing with Cash on Delivery")
        return {
            "method": "Cash on Delivery",
            "details": "Pay at delivery"
        }

    # ----------------------------
    # 3. CARD PAYMENT
    # ----------------------------
    elif choice == "3":
        user_cards = cards.get(bill_id, [])

        if user_cards:
            print("\nSaved Cards:")
            for i, c in enumerate(user_cards, 1):
                print(f"{i}. **** **** **** {c['number'][-4:]}")

            print("0. Add New Card")
            ch = input("Select: ")

            if ch != "0":
                return {
                    "method": "Card",
                    "details": user_cards[int(ch) - 1]
                }

        add = input("Add new card? (Y/N): ").lower()
        if add == "y":
            number = input("16-digit Card Number: ")
            expiry = input("Expiry (MM/YY): ")
            cvc = input("CVC (3 digits): ")

            card = {
                "number": number,
                "expiry": expiry,
                "cvc": cvc
            }

            cards.setdefault(bill_id, []).append(card)
            save_data(CARD_FILE, cards)

            return {
                "method": "Card",
                "details": card
            }

        print("Continuing with Cash on Delivery")
        return {
            "method": "Cash on Delivery",
            "details": "Pay at delivery"
        }

    else:
        print("Invalid choice — Defaulting to COD")
        return {
            "method": "Cash on Delivery",
            "details": "Pay at delivery"
        }




# =========================
# MAIN SYSTEM
# =========================
def main():
    while True:
        print("\n========== ORDER MANAGEMENT SYSTEM ==========")
        print("1. Buyer")
        print("2. Supplier")
        print("3. Exit")

        try:
            user_type = int(input("Enter choice: "))
        except ValueError:
            continue

        # =========================
        # BUYER
        # =========================
        if user_type == 1:
            while True:
                print(
                    "\nBuyer Menu"
                    "\n1. Grocery Shopping"
                    "\n2. View Cart"
                    "\n3. Place Order"
                    "\n4. Delivery Status"
                    "\n5. Exit"
                )

                try:
                    k = int(input("Enter choice: "))
                except ValueError:
                    continue

                if k == 1:
                    start_shopping()

                elif k == 2:
                    cart = get_cart()
                    if not cart:
                        print("Cart is empty!")
                    else:
                        print("\n----- CART -----")
                        for item in cart:
                            print(
                                f"{item['SubCategory']} | "
                                f"{item['Brand']} | "
                                f"Qty: {item['Quantity']} | "
                                f"Total: {item['Total']:.2f}"
                            )
                        print("----------------")

                elif k == 3:
                    cart = get_cart()
                    total = get_total()
                
                    if not cart:
                        print("No items in cart!")
                        continue
                    
                    os.makedirs("orders", exist_ok=True)
                
                    bill_id = input("Enter Bill Number (Cashier): ")
                
                    payment = payment_options(bill_id)
                
                    customer = {
                        "name": input("Customer Name: "),
                        "phone": input("Phone (optional): ")
                    }
                
                    order_data = {
                        "bill_id": bill_id,
                        "customer": customer,
                        "items": cart,
                        "total": total,
                        "payment": payment,
                        "delivery": {
                            "status": "Placed",
                            "days_left": 5
                        }
                    }
                
                    with open(f"orders/{bill_id}.json", "w") as f:
                        json.dump(order_data, f, indent=4)
                
                    print("\n----- BILL -----")
                    print(f"Bill ID   : {bill_id}")
                    print(f"Customer  : {customer['name']}")
                    for item in cart:
                        print(f"{item['SubCategory']} x {item['Quantity']} = {item['Total']:.2f}")
                    print(f"Grand Total: {total:.2f}")
                    print("----------------")
                
                    # ---------- DEDUCT INVENTORY ----------
                    for item in cart:
                        deduct_stock(item["SubCategory"], item["Quantity"])
                
                    clear_cart()
                    print("Order Placed Successfully!")



                elif k == 4:
                    delivery_status_buyer()

                elif k == 5:
                    break

        # =========================
        # SUPPLIER
        # =========================
        elif user_type == 2:
            pins = load_pins()
            pin = input("Enter 4-digit PIN: ")

            if not pin.isdigit() or len(pin) != 4:
                print("Invalid PIN format")
                continue

            if int(pin) not in pins:
                print("Access Denied")
                continue

            while True:
                print(
                    "\nSupplier Menu"
                    "\n1. View Orders"
                    "\n2. Add Seller PIN"
                    "\n3. Update Delivery Status"
                    "\n4. Update Inventory"
                    "\n5. Exit"
                )

                try:
                    s = int(input("Enter choice: "))
                except ValueError:
                    continue

                if s == 1:
                    view_all_orders()

                elif s == 2:
                    new_pin = input("Enter new 4-digit PIN: ")
                    if new_pin.isdigit() and len(new_pin) == 4:
                        pins.append(int(new_pin))
                        save_pins(pins)
                        print("Seller Added Successfully")
                    else:
                        print("Invalid PIN")

                elif s == 3:
                     update_delivery_status_seller()
                     
                elif s==4:
                    add_stock_seller()
                
                elif s==5:
                    break

        elif user_type == 3:
            print("Thanks for using the system!")
            break


# =========================
# RUN
# =========================
if __name__ == "__main__":
    main()
