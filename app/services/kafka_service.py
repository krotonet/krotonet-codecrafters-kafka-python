import socket
from server.kafka_response import build_response
from server.constants import PORT, CORRELATION_ID
import struct

class KafkaServer:
    def __init__(self):
        self.host = "localhost"
        self.port = PORT

    def start(self):
        print("Starting Kafka server...")
        with socket.create_server((self.host, self.port), reuse_port=True) as server:
            client_socket, addr = server.accept()
            print(f"Client connected from {addr}")
            self.handle_client(client_socket)

    def handle_client(self, client_socket):
        with client_socket:
            # Read some bytes from client (you can ignore the content for now)
            _ = client_socket.recv(1024)

            # Build and send response
            response_bytes = build_response(CORRELATION_ID)
            client_socket.sendall(response_bytes)
    
    def build_response(self, correlation_id):
        message_size = 4
        return struct.pack(">ii", message_size, correlation_id)