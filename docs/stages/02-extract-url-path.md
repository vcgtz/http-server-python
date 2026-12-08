# Stage 2: Extract URL path

[← Back to index](../README.md)

## Task

Read the request, get the **URL path**, and answer depending on the path:

| Request | Response |
|---|---|
| `GET / HTTP/1.1` | `HTTP/1.1 200 OK\r\n\r\n` |
| `GET /abcdefg HTTP/1.1` (any other path) | `HTTP/1.1 404 Not Found\r\n\r\n` |

The headers can be ignored in this stage.

## The big picture

```
 Client (curl)                         My server (port 4221)
      |                                        |
      |  1. connect  ───────────────────────>  |  accept() returns client_socket
      |  2. request  ───────────────────────>  |  recv(1024) -> bytes
      |                                        |  decode -> split lines -> request line
      |                                        |  "GET /abcdefg HTTP/1.1" -> path "/abcdefg"
      |  3. response <───────────────────────  |  path == "/" ? 200 OK : 404 Not Found
      |  4. close                              |  `with` closes the socket
      |                                        |  loop: back to accept() for the next client
```

## What I learned

### HTTP

- An HTTP **request** has 3 parts, like a response:
  1. **Request line**, for example `GET /index.html HTTP/1.1`
  2. **Headers** (zero or more), each one ending with `\r\n`
  3. **Body** (optional)
- The request line has 3 pieces, separated by spaces:

  | Piece | Meaning |
  |---|---|
  | `GET` | **HTTP method**: what the client wants to do (`GET` = "give me") |
  | `/index.html` | **Request target**: here, the URL path |
  | `HTTP/1.1` | HTTP version |

- A full request looks like this:

  ```
  GET /index.html HTTP/1.1\r\n     <- request line
  Host: localhost:4221\r\n         <- headers
  User-Agent: curl/7.64.1\r\n
  Accept: */*\r\n
  \r\n                             <- empty line: "no more headers"
                                   <- body (empty)
  ```

- `curl http://localhost:4221` (no path) sends the path `/`.
- **404 Not Found** is the status code for "this path doesn't exist".
- The request target has 4 possible formats. The URL path one is called
  **origin form**, and it's the most common. The others are for special cases,
  like proxies.

### Sockets

- `client_socket.recv(1024)` **waits** for data and returns up to 1024 **bytes**.
  1024 is the maximum per call, not the exact size.
- `recv()` returns **`b""`** (empty bytes) when the client closed the
  connection without sending anything.
- **Each `curl` is a new connection.** The server must call `accept()` again
  for each client, so `accept()` goes inside a `while True:` loop.

### Python

- **`.decode()`** is the opposite of `.encode()`: it turns `bytes` into `str`.
- **`str.split(sep)`** cuts a string into a list:

  ```python
  "a,b,c".split(",")    # ['a', 'b', 'c']
  ```

- **Unpacking is safer than indexes**:

  ```python
  method, path, version = line.split(" ")   # clear, one line
  ```

  If the line doesn't have exactly 3 parts, Python raises a clear `ValueError`
  right away (`not enough values to unpack (expected 3, got 1)`).
  With `chunks[1]` I got an `IndexError` instead, deeper in the code.
- **Truthiness**: empty values (`b""`, `""`, `[]`, `{}`, `0`, `None`) count as
  false. So `if not raw_request:` means "if the request is empty".
- **`continue`** jumps to the next loop iteration.
- **Leaving a `with` block in any way** (normal end, `continue`, `return`, an
  error) still runs the cleanup. The socket is closed even after `continue`.
- **Modules**: I split the code into files, one job each:
  - `app/constants.py` has `CRLF`, `HTTP_VERSION` and `REASON_PHRASES`
  - `app/request.py` has the `Request` class and the parsing functions
  - `app/response.py` has the `Response` class, which builds the response
  - `app/main.py` only accepts clients and chooses the status code

  I import them with `from app.request import parse_request`.
- **A dict as a lookup table**: `REASON_PHRASES = {200: "OK", 404: "Not Found"}`.
  `REASON_PHRASES[404]` gives `"Not Found"`. A new status is one new line.
  - If the key doesn't exist, Python raises **`KeyError`**.
  - Name a dict for what you **get** from it: `REASON_PHRASES`, not `STATUS_CODE`.
  - The standard library has these phrases too:
    `from http import HTTPStatus` → `HTTPStatus(404).phrase` gives `"Not Found"`.
- **Special methods ("dunder" methods)**: methods with two underscores on
  both sides, like `__init__`. Python calls them for you:

  | I write | Python calls |
  |---|---|
  | `Response(200)` | `Response.__init__(...)` |
  | `str(x)` | `x.__str__()` |
  | `bytes(response)` | `response.__bytes__()` |

  So `client_socket.sendall(bytes(response))` reads like plain Python.
- **Positive conditions are easier to read**: `if target == "/":` is clearer
  than `if target != "/": ... else: ...`.
- **Conditional expression** (one-line `if`): `size = "big" if n > 10 else "small"`.
- **Class with only data**: `Request` only stores values (method, target,
  version). The parsing lives in functions, in one place.
  (Later: `@dataclass` can write the `__init__` for this kind of class.)
- **Keyword arguments**: `Request(target=target, ...)` is easy to read.
- **Type hints**: `list[str]` says what's inside the list.
  `tuple[str, str, str]` says the function returns 3 strings.
- **Naming**:
  - one underscore `_name` = "internal, don't use from outside" (the normal choice)
  - two underscores `__name` turn on **name mangling** (Python renames it to
    `_ClassName__name`). Only for rare inheritance cases.
  - The name should match the value: a list of lines is `lines`, not `request`.
- **PEP 8**:
  - 2 blank lines between top-level functions and classes
  - add a **trailing comma** after the last argument when the call is split
    over several lines
  - one space around `=`: `HTTP_VERSION = "HTTP/1.1"`, not `HTTP_VERSION  =`
  - line length: 79 characters in PEP 8 (`ruff` and `black` use 88). To make
    a long line shorter, build a part first in its own variable (`status_line`).
- **Comments must change with the code**. After the refactor, a comment in
  `main.py` still said "so we encode", but the encoding had moved to
  `Response`. A wrong comment is worse than no comment.
- **Tools**: a **linter** (`ruff check`) finds problems like unused imports.
  A **formatter** (`ruff format`, `black`) fixes the style for you.
  Install with `uv add --dev ruff`, run with `uv run ruff check app/`.

### Git

- New files are **untracked** until I `git add` them. If `main.py` imports a
  file that isn't committed, the CodeCrafters servers fail with
  `ModuleNotFoundError`, even if it works on my computer.
- Good commit message: short, imperative ("parse", "add", "fix"), says what changed.
- `codecrafters submit` commits any changes that aren't committed yet. To use
  my own message, I commit first and then submit.

## Problems / questions I had

- **The second request got "connection refused".**
  The server accepted one client and then the program ended. Fix: a
  `while True:` loop around `accept()`.
- **A client that sent nothing crashed the server.**
  `recv()` returned `b""`, the split gave `[""]`, and the unpacking failed.
  With the loop, this error stopped the **whole server**, not only one request.
  Fix: `if not raw_request: continue`.
- **Where should the parsing live?**
  At first it was split between `parse_request()` and `Request.__init__`.
  Now all the parsing is in functions, and `Request` only holds the data.
- **After the refactor, every 404 crashed the server (`KeyError: 404`).**
  I wrote `400: "Not Found"` in the dict, not `404`. `Response(404)` looked up
  a key that didn't exist. The error left the loop and stopped the whole server.
  Fix: `404: "Not Found"`. (`400` is "Bad Request".)
  Lesson: right now **any** error inside the loop stops the server, even a typo.
  Always test both paths (`/` and another path) after a refactor.

## Key code

`app/request.py`

```python
class Request:
    def __init__(self, http_method: str, target: str, http_version: str):
        self.http_method = http_method
        self.target = target
        self.http_version = http_version
        self.headers = {}
        self.body = ""


def parse_request(raw_request: bytes) -> Request:
    request_string = raw_request.decode()
    request_data = request_string.split(CRLF)

    http_method, target, http_version = parse_request_line(request_data)

    return Request(
        http_method=http_method,
        target=target,
        http_version=http_version,
    )


def parse_request_line(lines: list[str]) -> tuple[str, str, str]:
    http_method, target, http_version = lines[0].split(" ")

    return http_method, target, http_version
```

`app/constants.py`

```python
CRLF = "\r\n"

REASON_PHRASES = {
    200: "OK",
    404: "Not Found",
}

HTTP_VERSION = "HTTP/1.1"
```

`app/response.py`

```python
class Response:
    def __init__(self, status_code: int):
        self.status_code = status_code
        self.reason_phrase = REASON_PHRASES[self.status_code]
        self.http_version = HTTP_VERSION

    def __bytes__(self) -> bytes:
        status_line = f"{self.http_version} {self.status_code} {self.reason_phrase}"
        response_str = f"{status_line}{CRLF}{CRLF}"

        return response_str.encode()
```

`app/main.py`

```python
while True:
    client_socket, _ = server_socket.accept()

    with client_socket:
        raw_request = client_socket.recv(1024)

        if not raw_request:
            continue

        request = parse_request(raw_request)

        if request.target == "/":
            response = Response(200)
        else:
            response = Response(404)

        client_socket.sendall(bytes(response))
```

## Test it

```sh
./your_program.sh                          # terminal 1
curl -v http://localhost:4221/abcdefg      # terminal 2 -> "< HTTP/1.1 404 Not Found"
curl -v http://localhost:4221              # terminal 2 -> "< HTTP/1.1 200 OK"
```

Debug tip: `print(repr(request_string))` shows the hidden `\r\n` characters.

## Limits for now

- The server handles **one client at a time**. A slow client blocks everyone
  else. (Later: threads for many clients at the same time.)
- `recv(1024)` reads only once. A big request (more than 1024 bytes, or one
  that arrives in pieces) would be cut.
- Headers and body are not parsed yet (`headers` and `body` are empty).
- **Any error inside the loop stops the whole server**: for example, a request
  line without 3 parts (`ValueError`) or a status code missing from
  `REASON_PHRASES` (`KeyError`).
- `Response` has no headers and no body yet.
