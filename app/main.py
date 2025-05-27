import socket  # noqa: F401


def main():
    # You can use print statements as follows for debugging,
    # they'll be visible when running tests.
    print("Logs from your program will appear here!")

    server = socket.create_server(("localhost", 9092), reuse_port=True)
    connection, address = server.accept()
    _ = connection.recv(4096)
    correlation_id = 7
    header = struct.pack(">i", correlation_id)
    message_size = struct.pack(">i", len(header))
    response = message_size + header
    connection.sendall(response)
    connection.close()


if __name__ == "__main__":
    main()
