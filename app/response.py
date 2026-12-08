from app.constants import REASON_PHRASES, HTTP_VERSION, CRLF


class Response:
    """An HTTP response. Use bytes(response) to get the data to send."""

    def __init__(self, status_code: int):
        self.status_code = status_code
        self.reason_phrase = REASON_PHRASES[self.status_code]
        self.http_version = HTTP_VERSION

    def __bytes__(self) -> bytes:
        status_line = f"{self.http_version} {self.status_code} {self.reason_phrase}"
        # The empty line (second CRLF) means "no more headers".
        response_str = f"{status_line}{CRLF}{CRLF}"

        return response_str.encode()
