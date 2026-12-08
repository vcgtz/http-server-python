from app.constants import CRLF


class Request:
    """The parts of an HTTP request."""

    def __init__(self, http_method: str, target: str, http_version: str):
        self.http_method = http_method
        self.target = target
        self.http_version = http_version
        # Not used yet. Filled in later stages.
        self.headers = {}
        self.body = ""


def parse_request(raw_request: bytes) -> Request:
    """Turn the raw bytes from the socket into a Request."""
    request_string = raw_request.decode()
    request_data = request_string.split(CRLF)

    http_method, target, http_version = parse_request_line(request_data)

    return Request(
        http_method=http_method,
        target=target,
        http_version=http_version,
    )


def parse_request_line(lines: list[str]) -> tuple[str, str, str]:
    """Split the first line, e.g. "GET /index.html HTTP/1.1", into 3 parts."""
    http_method, target, http_version = lines[0].split(" ")

    return http_method, target, http_version
