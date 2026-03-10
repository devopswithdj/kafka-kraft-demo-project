
import json

from confluent_kafka import Consumer

consumer_config = {
    'bootstrap.servers': 'localhost:9092',
    'group.id': 'order-tracker',
    'auto.offset.reset': 'earliest'
}

consumer = Consumer(consumer_config)

consumer.subscribe(['orders'])

print('Consumer is running and subscribed to topic ...')

try:
    while True:
        msg = consumer.poll(1.0)
        if msg is None:
            continue
        if msg.error():
            print(f'Consumer error: {msg.error()}')
            continue
        
        value = msg.value().decode('utf-8')
        order = json.loads(value)
        print(f'Received order: {order["order_id"]} from customer {order["user"]} with total price {order["total_price"]}')
except KeyboardInterrupt:
    pass
finally:    consumer.close()

