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

                # Choose the response from the path. Check the exact "/"
                # first, then the paths that start with a prefix.
                if request.target == "/":
                    response = Response(status_code=200)
                elif request.target.startswith("/echo/"):
                    # "/echo/abc" -> send back "abc" as the body.
                    body = request.target.removeprefix("/echo/")
                    response = Response(status_code=200, body=body)
                else:
                    response = Response(status_code=404)

                # bytes(response) calls Response.__bytes__().
                # sendall() sends all the data (send() might send only part).
                client_socket.sendall(bytes(response))


if __name__ == "__main__":
    main()
