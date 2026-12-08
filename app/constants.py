# HTTP uses CRLF (carriage return + line feed) to end each line, not just "\n".
CRLF = "\r\n"

REASON_PHRASES = {
    200: "OK",
    404: "Not Found",
}

HTTP_VERSION = "HTTP/1.1"
