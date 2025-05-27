import socket  # noqa: F401
from app.services.kafka_service import KafkaServer


def main():
    # You can use print statements as follows for debugging,
    # they'll be visible when running tests.
    print("Logs from your program will appear here!")
    
    server = KafkaServer()
    server.start()


if __name__ == "__main__":
    main()
