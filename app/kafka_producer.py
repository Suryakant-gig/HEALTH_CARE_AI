
import pandas as pd, json, time
from kafka import KafkaProducer
import os
from kafka import KafkaProducer
import json
import time
from data  rr_extractor import extract_rr

producer = KafkaProducer(
    bootstrap_servers="localhost:9092",
    value_serializer=lambda v: json.dumps(v).encode("utf-8")
)

rr_values = extract_rr()

for i, rr in enumerate(rr_values):
    message = {
        "patient_id": "100",
        "rr_interval": float(rr),
        "index": i
    }

    producer.send("heart-stream", message)
    print("Sent:", message)

    time.sleep(0.5)