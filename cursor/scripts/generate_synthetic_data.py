import json
import random
from datetime import datetime, timedelta
from pathlib import Path


def daterange(start_days_ago: int = 180):
    base = datetime.now()
    delta = timedelta(days=random.randint(0, start_days_ago))
    return (base - delta).strftime("%Y-%m-%dT%H:%M:%S")


def money(value: float) -> float:
    return round(value + 1e-9, 2)


def main():
    random.seed(42)
    data_dir = Path("data")
    data_dir.mkdir(parents=True, exist_ok=True)

    first_names = [
        "Ava",
        "Liam",
        "Noah",
        "Emma",
        "Olivia",
        "Ethan",
        "Sophia",
        "Mason",
        "Isabella",
        "Logan",
        "Mia",
        "Lucas",
        "Charlotte",
        "Harper",
        "Amelia",
        "Elijah",
        "James",
        "Evelyn",
        "Benjamin",
        "Henry",
        "Grace",
        "Chloe",
        "Nora",
        "Caleb",
        "Wyatt",
    ]
    last_names = [
        "Johnson",
        "Smith",
        "Brown",
        "Davis",
        "Miller",
        "Wilson",
        "Moore",
        "Taylor",
        "Anderson",
        "Thomas",
        "Jackson",
        "White",
        "Harris",
        "Martin",
        "Thompson",
        "Garcia",
        "Martinez",
        "Robinson",
        "Clark",
        "Rodriguez",
        "Lewis",
        "Lee",
        "Walker",
        "Hall",
        "Allen",
    ]
    loyalty_tiers = ["bronze", "silver", "gold", "platinum"]

    customers = []
    for i in range(25):
        first = first_names[i]
        last = last_names[i]
        customers.append(
            {
                "customer_id": f"C{i+1:04d}",
                "first_name": first,
                "last_name": last,
                "email": f"{first.lower()}.{last.lower()}@example.com",
                "phone": f"+1-202-555-{random.randint(1000,9999)}",
                "created_at": daterange(365),
                "loyalty_tier": random.choice(loyalty_tiers),
            }
        )

    categories = ["Electronics", "Home", "Beauty", "Outdoors", "Toys", "Books"]
    product_names = [
        ("Wireless Earbuds", "Electronics"),
        ("Smartphone Stand", "Electronics"),
        ("4K Monitor", "Electronics"),
        ("Espresso Maker", "Home"),
        ("Air Fryer", "Home"),
        ("Robot Vacuum", "Home"),
        ("Scented Candle Set", "Beauty"),
        ("Skincare Bundle", "Beauty"),
        ("Yoga Mat", "Outdoors"),
        ("Camping Lantern", "Outdoors"),
        ("Hiking Backpack", "Outdoors"),
        ("Board Game Set", "Toys"),
        ("STEM Kit", "Toys"),
        ("Building Blocks", "Toys"),
        ("Thriller Novel", "Books"),
        ("Cookbook", "Books"),
        ("Wireless Charger", "Electronics"),
        ("Smart Thermostat", "Home"),
        ("Noise-canceling Headphones", "Electronics"),
        ("Desk Organizer", "Home"),
        ("Water Bottle", "Outdoors"),
        ("Gaming Mouse", "Electronics"),
        ("LED Strip Lights", "Home"),
        ("Portable Speaker", "Electronics"),
        ("Fitness Tracker", "Electronics"),
    ]

    products = []
    for i, (name, cat) in enumerate(product_names, start=1):
        price = random.uniform(15, 450)
        products.append(
            {
                "product_id": f"P{i:04d}",
                "name": name,
                "category": cat,
                "price": money(price),
                "stock": random.randint(25, 250),
                "created_at": daterange(400),
            }
        )

    shipping_methods = ["standard", "express", "same_day"]
    order_statuses = ["processing", "fulfilled", "shipped", "delivered"]
    payment_methods = ["card", "paypal", "bank_transfer", "wallet"]
    payment_statuses = ["authorized", "captured", "refunded"]

    orders = []
    order_items = []
    payments = []

    order_counter = 30
    for i in range(1, order_counter + 1):
        order_id = f"O{i:04d}"
        customer = random.choice(customers)
        order_date = daterange(120)
        num_items = random.randint(1, 5)
        selected_products = random.sample(products, num_items)
        total_amount = 0.0
        for idx, product in enumerate(selected_products, start=1):
            quantity = random.randint(1, 3)
            line_total = money(product["price"] * quantity)
            total_amount += line_total
            order_items.append(
                {
                    "order_item_id": f"OI{i:04d}-{idx}",
                    "order_id": order_id,
                    "product_id": product["product_id"],
                    "quantity": quantity,
                    "unit_price": product["price"],
                    "line_total": line_total,
                }
            )
        total_amount = money(total_amount)
        order_status = random.choice(order_statuses)
        orders.append(
            {
                "order_id": order_id,
                "customer_id": customer["customer_id"],
                "order_date": order_date,
                "status": order_status,
                "shipping_method": random.choice(shipping_methods),
                "total_amount": total_amount,
            }
        )
        payments.append(
            {
                "payment_id": f"PAY{i:04d}",
                "order_id": order_id,
                "payment_date": order_date,
                "amount": total_amount,
                "method": random.choice(payment_methods),
                "status": random.choice(payment_statuses),
                "transaction_ref": f"TXN{i:06d}",
            }
        )

    def export_json(filename: str, payload):
        with open(data_dir / filename, "w", encoding="utf-8") as fh:
            json.dump(payload, fh, indent=2)

    export_json("customers.json", customers)
    export_json("products.json", products)
    export_json("orders.json", orders)
    export_json("order_items.json", order_items)
    export_json("payments.json", payments)


if __name__ == "__main__":
    main()

