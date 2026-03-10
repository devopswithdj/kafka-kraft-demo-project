import json
import uuid
from confluent_kafka import Producer

producer_config = {
    'bootstrap.servers': 'localhost:9092',
}

producer = Producer(producer_config)

def delivery_report(err, msg):
    if err is not None:
        print(f'Message delivery failed: {err}')
    else:
        print(f'Message Delivered {msg.value().decode("utf-8")}')
        print(f'Message delivered to {msg.topic()} [{msg.partition()}] at offset {msg.offset()}')

order = {
    'order_id': str(uuid.uuid4()),
    'user': "dhanu",
    'items': [
        {'item_id': 1, 'quantity': 2},
        {'item_id': 2, 'quantity': 1}
    ],
    'total_price': 29.99
}

value = json.dumps(order)
encode_value = value.encode('utf-8')

producer.produce('orders', value=encode_value, callback=delivery_report)
producer.flush()