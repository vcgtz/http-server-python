import socket


CRLF = "\r\n"


def main():
    with socket.create_server(("localhost", 4221), reuse_port=True) as server_socket:
        client_socket, _ = server_socket.accept()  # wait for client

        with client_socket:
            http_version = "HTTP/1.1"
            status_code = "200"
            reason_phrase = "OK"

            response = f"{http_version} {status_code} {reason_phrase}{CRLF}{CRLF}"

            client_socket.sendall(response.encode())


if __name__ == "__main__":
    main()
