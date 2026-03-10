# kafka-kraft-demo-project
Understanding Kafka using a demo order application which uses KRaft as the orchestrator instead of zookeeper

python -m venv .venv

docker exec -it kafka kafka-topics --list --bootstrap-server localhost:9092

https://docs.confluent.io/kafka/operations-tools/kafka-tools.html#manage-topics-partitions-and-replication