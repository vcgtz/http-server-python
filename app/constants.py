# HTTP ends each line with CRLF ("\r\n"), not just "\n".
CRLF = "\r\n"

# Status code -> reason phrase, e.g. 404 -> "Not Found".
REASON_PHRASES = {
    200: "OK",
    404: "Not Found",
}

HTTP_VERSION = "HTTP/1.1"
