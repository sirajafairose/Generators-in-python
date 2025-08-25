#Lazy Product Inventory Viewer

# --- Mock inventory database ---
inventory = [
    {"id": 1, "name": "Laptop", "stock": 10},
    {"id": 2, "name": "Mouse", "stock": 0},   # out of stock
    {"id": 3, "name": "Keyboard", "stock": 5},
    {"id": 4, "name": "Monitor", "stock": 0}, # out of stock
    {"id": 5, "name": "Headphones", "stock": 8},
    {"id": 6, "name": "Charger", "stock": 2},
    {"id": 7, "name": "USB Hub", "stock": 3},
    {"id": 8, "name": "Webcam", "stock": 1},
    {"id": 9, "name": "Microphone", "stock": 0}, # out of stock
    {"id": 10, "name": "Tablet", "stock": 4},
]


# --- Generator to yield products with pagination ---
def product_paginator(products, page_size=5):
    count = 0
    for product in products:
        yield product
        count += 1
        if count % page_size == 0:
            input("\n--- Scroll for next page (press Enter) ---\n")
    # When finished, StopIteration is raised automatically


# --- Generator expression to filter out-of-stock products ---
available_products = (p for p in inventory if p["stock"] > 0)


# --- Use paginator ---
print("Displaying available products:\n")
try:
    for prod in product_paginator(available_products, page_size=5):
        print(f"ID: {prod['id']} | Name: {prod['name']} | Stock: {prod['stock']}")
except StopIteration:
    print("\n✅ End of inventory.")

