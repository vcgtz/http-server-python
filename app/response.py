from app.constants import REASON_PHRASES, HTTP_VERSION, CRLF


class Response:
    """An HTTP response. Use bytes(response) to get the data to send."""

    def __init__(
            self,
            status_code: int,
            body: str = "",
            content_type: str = "text/plain",
    ):
        self.status_code = status_code
        self.reason_phrase = REASON_PHRASES[self.status_code]
        self.http_version = HTTP_VERSION
        self.body = body
        self.content_type = content_type
        # The client needs both headers to read the body.
        # Content-Length counts bytes, not characters ("é" is 2 bytes).
        self.headers = {
            "Content-Type": self.content_type,
            "Content-Length": str(len(self.body.encode())),
        }

    def __bytes__(self) -> bytes:
        status_line = f"{self.http_version} {self.status_code} {self.reason_phrase}"

        # One "Name: value" line per header. join() puts CRLF only
        # *between* the lines, not after the last one.
        headers = []
        for header, value in self.headers.items():
            headers.append(f"{header}: {value}")
        headers_line = CRLF.join(headers)

        # After the headers: the 1st CRLF ends the last header line, and the
        # 2nd CRLF is the empty line ("no more headers"). Then the body.
        response_str = f"{status_line}{CRLF}{headers_line}{CRLF}{CRLF}{self.body}"

        return response_str.encode()
