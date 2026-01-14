# 🛒 Advanced Grocery Store & Order Management System

A high-fidelity Python CLI application designed for end-to-end grocery retail operations. This system integrates dynamic pricing, a multi-layered inventory backend, automated taxation, and a secure supplier management portal.

## 🏗️ System Architecture

The system is built on a modular three-tier architecture:

* **`order_placement_pbl.py` (The Master Controller):** Manages the primary user interface, role switching (Buyer/Supplier), payment processing logic, and order lifecycle management.
* **`EMS2.py` (Storefront & Transaction Engine):** Handles the product database, shopping cart operations, category-based tax calculation, and bill formatting.
* **`inventory.py` (Data Persistence Layer):** Manages the `inventory.json` database, performs real-time stock checks, and handles post-purchase stock deduction.

---

## ✨ Features

### 👤 Buyer Experience
* **Deep Product Catalog:** Shop through categories like Food Grains, Cooking Essentials, Dairy, Fruits, Vegetables, Snacks, Frozen Foods, Household, Personal Care, and Baby/Health Care.
* **Intelligent Quantity Selection:** Native support for various units including KG, Dozens, Packets, and Piece-based quantities for frozen foods.
* **Smart Inventory Guard:** The system prevents adding items to the cart if they are out of stock or if the requested quantity exceeds current stock levels.
* **Multi-Channel Payments:** Integrated options for Cash on Delivery (COD), E-Wallets (JazzCash/EasyPaisa), and Credit/Debit Card management.
* **Order Tracking:** Buyers can verify their order status and "Days Left" for delivery using their unique Bill ID.

### 🚛 Supplier & Management Portal
* **Security:** Access is restricted via a 4-digit PIN system (Default: `0000`).
* **Logistics Management:** Update delivery statuses through stages: *Placed*, *Dispatched*, *Out for Delivery*, and *Delivered*.
* **Global Inventory Updates:** replenishes stock category-wide (e.g., adding stock to all items in "Food Grains" at once).
* **Order Auditing:** Review full itemized histories of all placed orders including brand names and totals.

---

## 📊 Business Rules & Logic

### 💰 Automated Taxation Table
The system calculates the final total by applying specific tax multipliers based on the item category:

| Category | Tax Rate |
| :--- | :--- |
| Food Grains & Staples / Fruits / Vegetables | 1.01 - 1.02 (1-2%) |
| Dairy Products | 1.03 (3%) |
| Baby & Health Care | 1.04 (4%) |
| Cooking Essentials | 1.05 (5%) |
| Household & Personal Care | 1.06 (6%) |
| Frozen & Packaged Foods | 1.07 (7%) |
| Snacks & Beverages | 1.08 (8%) |

### 📦 Inventory Thresholds
Automated alerts are triggered based on unit types:
* **KG items:** Low stock alert at ≤ 30kg.
* **Dozen/Pack items:** Low stock alert at ≤ 10 units.

---

## 📂 File Hierarchy
* **`orders/`**: Contains JSON records of every transaction.
* **`payments/`**: Stores `wallets.json` and `cards.json` for persistent customer data.
* **`inventory.json`**: The live database for stock levels.
* **`pin.json`**: Stores authorized access codes for the Supplier menu.

---

## 🚀 Installation & Usage

1.  **Environment:** Ensure you have Python 3.x installed.
2.  **Deployment:** Place `order_placement_pbl.py`, `EMS2.py`, and `inventory.py` in the same directory.
3.  **Launch:**
    ```bash
    python order_placement_pbl.py
    ```
4.  **Initial Setup:** The system will automatically generate `inventory.json` with default stock levels (e.g., 100kg Wheat Atta, 30 Dozen Eggs) upon first run.

---

## 📝 Developer Notes
* **Customization:** Product prices and tax rates can be modified directly in the `PRICE_TABLE` and `CATEGORY_TAX` dictionaries within `EMS2.py`.
* **Data Integrity:** Post-order, the system automatically triggers `deduct_stock()` to ensure the storefront reflects real-world availability.
