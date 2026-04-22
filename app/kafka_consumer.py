
from kafka import KafkaConsumer
import json

consumer = KafkaConsumer(
    "heart-stream",
    bootstrap_servers="localhost:9092",
    auto_offset_reset="earliest",
    value_deserializer=lambda x: json.loads(x.decode("utf-8")),
)

for m in consumer:
    print("received:", m.value)