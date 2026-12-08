from app.constants import REASON_PHRASES, HTTP_VERSION, CRLF


class Response:
    def __init__(self, status_code: int):
        self.status_code = status_code
        self.reason_phrase = REASON_PHRASES[self.status_code]
        self.http_version = HTTP_VERSION

    def __bytes__(self) -> bytes:
        # Status line + an empty line. The empty line (second CRLF) tells
        # the client that the headers are finished (we have no headers).
        status_line = f"{self.http_version} {self.status_code} {self.reason_phrase}"
        response_str = f"{status_line}{CRLF}{CRLF}"

        # Sockets send bytes, not str, so we encode.
        return response_str.encode()
