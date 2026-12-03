import socket


# HTTP uses CRLF (carriage return + line feed) to end each line, not just "\n".
CRLF = "\r\n"


def main():
    # `with` closes the sockets automatically, even if an error happens.
    with socket.create_server(("localhost", 4221), reuse_port=True) as server_socket:
        # accept() blocks until a client connects. It returns a NEW socket to
        # talk to that client, and the client's address (not needed here).
        client_socket, _ = server_socket.accept()

        with client_socket:
            http_version = "HTTP/1.1"
            status_code = "200"
            reason_phrase = "OK"

            # Status line + an empty line. The empty line (second CRLF) tells
            # the client that the headers are finished (we have no headers).
            response = f"{http_version} {status_code} {reason_phrase}{CRLF}{CRLF}"

            # Sockets send bytes, not str, so we encode. sendall() keeps
            # sending until all the data is sent (send() might send only part).
            client_socket.sendall(response.encode())


if __name__ == "__main__":
    main()
