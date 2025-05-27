import socket
import struct

class KafkaServer:
    def __init__(self):
        self.host = "localhost"
        self.port = PORT

    def start(self):
        print("Starting Kafka server...")
        server = socket.create_server(("localhost", 9092), reuse_port=True)
        while True:
            connection, address = server.accept()  # wait for client
            _ = connection.recv(4096)  # receive the incoming request
            correlation_id = 7
            header = struct.pack(">i", correlation_id)  # pack the correlation ID
            message_size = struct.pack(
                ">i", 4 + len(header)
            )  # size of header only (4 bytes)
            response = message_size + header  # construct response
            connection.sendall(response)  # send the response back to client
            # connection.close()  # close the connection

    def handle_client(self, client_socket):
        # Read some bytes from client (you can ignore the content for now)
        print("Waiting for client request...")
        req = client_socket.recv(4096)
        print(f"Received request: {req}")

        # Build and send response
        response_bytes = build_response()
        client_socket.sendall(response_bytes)
        print("Response sent to client.")

    def build_response(self):
        header = struct.pack(
            ">i", 7
        )
        message_size = struct.pack(
            ">i", 4 + len(header)
        )  # size of header only (4 bytes)
        response = message_size + header
        return response