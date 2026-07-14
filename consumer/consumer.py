import json

import psycopg2
from kafka import KafkaConsumer

consumer = KafkaConsumer(
    "orders",
    bootstrap_servers="kafka:9092",
    auto_offset_reset="earliest",
    enable_auto_commit=True,
    group_id="warehouse-loader-v2",
    consumer_timeout_ms=60000,
    value_deserializer=lambda v: json.loads(v.decode("utf-8")),
)

conn = psycopg2.connect(host="postgres", dbname="salesdb", user="sales", password="sales")
cur = conn.cursor()

count = 0
for msg in consumer:
    cur.execute("INSERT INTO raw.orders (payload) VALUES (%s)", (json.dumps(msg.value),))
    count += 1

conn.commit()
cur.close()
conn.close()
print(f"Loaded {count} orders into raw.orders")
