import socket

from app.request import parse_request
from app.response import Response


def main():
    with socket.create_server(("localhost", 4221), reuse_port=True) as server_socket:
        # Keep the server running: each curl is a new connection.
        while True:
            # Wait for a client. accept() gives a new socket for that client.
            client_socket, _ = server_socket.accept()

            # `with` closes the client socket when we are done (also on error).
            with client_socket:
                # Read the request (up to 1024 bytes).
                raw_request = client_socket.recv(1024)

                # b"" means the client closed without sending anything.
                if not raw_request:
                    continue

                request = parse_request(raw_request)

                if request.target == "/":
                    response = Response(200)
                else:
                    response = Response(404)

                # bytes(response) calls Response.__bytes__().
                # sendall() sends all the data (send() might send only part).
                client_socket.sendall(bytes(response))


if __name__ == "__main__":
    main()
