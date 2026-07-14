import json
import random
import sys
import time
import traceback
from datetime import datetime

print("DEBUG: script started", flush=True)

from faker import Faker
from kafka import KafkaProducer

print("DEBUG: imports done, connecting to kafka...", flush=True)

fake = Faker()
try:
    producer = KafkaProducer(
        bootstrap_servers="kafka:9092",
        value_serializer=lambda v: json.dumps(v).encode("utf-8"),
    )
    print("DEBUG: connected to kafka", flush=True)
except Exception:
    print("DEBUG: failed to connect to kafka", flush=True)
    traceback.print_exc()
    sys.exit(1)

PRODUCTS = [
    ("P1", "Wireless Mouse", 19.99),
    ("P2", "Mechanical Keyboard", 49.99),
    ("P3", "USB-C Hub", 24.99),
    ("P4", "Laptop Stand", 34.99),
    ("P5", "Webcam", 39.99),
]


def make_order():
    pid, name, price = random.choice(PRODUCTS)
    return {
        "order_id": fake.uuid4(),
        "customer_id": fake.uuid4(),
        "customer_name": fake.name(),
        "product_id": pid,
        "product_name": name,
        "quantity": random.randint(1, 3),
        "unit_price": price,
        "order_ts": datetime.utcnow().isoformat(),
    }


if __name__ == "__main__":
    print("Producer started, sending orders to Kafka...", flush=True)
    try:
        while True:
            order = make_order()
            producer.send("orders", order)
            print("sent:", order["order_id"], flush=True)
            time.sleep(random.uniform(1, 3))
    except Exception:
        print("DEBUG: crashed in main loop", flush=True)
        traceback.print_exc()
        sys.exit(1)
