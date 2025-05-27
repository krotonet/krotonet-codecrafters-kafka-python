import socket
import struct

class KafkaServer:
    def __init__(self):
        self.host = "localhost"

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
        
        correlation_id = 7
        message_length = 4
        header = struct.pack(">i", correlation_id)
        message_size = struct.pack(">i", message_length + len(header))  # size of header only (4 bytes)
        response = message_size + header
        print(f"Sending response: {response}")
        client_socket.sendall(response)

    def build_response(self):
        header = struct.pack(">i", 7)
        message_size = struct.pack(">i", 4 + len(header))  # size of header only (4 bytes)
        response = message_size + header
        return response