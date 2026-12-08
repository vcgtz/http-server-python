from app.constants import CRLF


class Request:
    def __init__(self, http_method: str, target: str, http_version: str):
        self.http_method = http_method
        self.target = target
        self.http_version = http_version
        self.headers = {}
        self.body = ""


def parse_request(raw_request: bytes) -> Request:
    # Sockets give us bytes; decode() turns them into a str we can split.
    request_string = raw_request.decode()
    # Each line of an HTTP request ends with CRLF.
    request_data = request_string.split(CRLF)

    http_method, target, http_version = parse_request_line(request_data)

    return Request(
        http_method=http_method,
        target=target,
        http_version=http_version,
    )


def parse_request_line(lines: list[str]) -> tuple[str, str, str]:
    # The first line is the request line: "GET /index.html HTTP/1.1".
    # Unpacking fails with a clear ValueError if it doesn't have 3 parts.
    http_method, target, http_version = lines[0].split(" ")

    return http_method, target, http_version
