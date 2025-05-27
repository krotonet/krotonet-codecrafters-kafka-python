import socket
import struct

PORT = 9092
CORRELATION_ID = 7

class KafkaServer:
    def __init__(self):
        self.host = "localhost"
        self.port = PORT

    def start(self):
        print("Starting Kafka server...")
        server = socket.create_server(("localhost", 9092), reuse_port=True)
        while True:
            client_socket, addr = server.accept()
            print(f"Client connected from {addr}")
            self.handle_client(client_socket)
            client_socket.close()

    def handle_client(self, client_socket):
        # Read some bytes from client (you can ignore the content for now)
        print("Waiting for client request...")
        req = client_socket.recv(4096)
        print(f"Received request: {req}")

        # Build and send response
        response_bytes = build_response(CORRELATION_ID)
        client_socket.sendall(
            b"\x00\x00\x00\x00\x00\x00\x00\x07"
        )

    def build_response(self, correlation_id):
        header = struct.pack(
            ">ii", 0, correlation_id
        )
        message_size = struct.pack(
            ">i", 4 + len(header)
        )  # size of header only (4 bytes)
        response = message_size + header
        return response