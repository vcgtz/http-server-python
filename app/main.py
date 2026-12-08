import socket

from app.constants import CRLF
from app.request import parse_request


def main():
    # `with` closes the sockets automatically, even if an error happens.
    with socket.create_server(("localhost", 4221), reuse_port=True) as server_socket:
        # Each client (each curl) opens a new connection, so we loop to keep
        # accepting clients. Without the loop the program ends after one.
        while True:
            # accept() blocks until a client connects. It returns a NEW socket to
            # talk to that client, and the client's address (not needed here).
            client_socket, _ = server_socket.accept()

            with client_socket:
                # request
                # recv() waits for data and returns up to 1024 bytes (enough
                # for the small requests we get for now).
                raw_request = client_socket.recv(1024)

                # Empty bytes (b"") mean the client closed without sending
                # anything. Skip it, or parsing fails and stops the server.
                # `continue` still leaves the `with`, so the socket is closed.
                if not raw_request:
                    continue

                request = parse_request(raw_request)

                # response
                http_version = "HTTP/1.1"
                status_code = 200
                reason_phrase = "OK"

                if request.target != "/":
                    status_code = 404
                    reason_phrase = "Not Found"

                # Status line + an empty line. The empty line (second CRLF) tells
                # the client that the headers are finished (we have no headers).
                response = f"{http_version} {status_code} {reason_phrase}{CRLF}{CRLF}"

                # Sockets send bytes, not str, so we encode. sendall() keeps
                # sending until all the data is sent (send() might send only part).
                client_socket.sendall(response.encode())


if __name__ == "__main__":
    main()
