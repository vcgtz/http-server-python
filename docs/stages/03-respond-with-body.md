# Stage 3: Respond with body

[← Back to index](../README.md)

## Task

Add the **`/echo/{str}`** endpoint. It sends back the string from the path as
the **response body**, with two headers:

```
GET /echo/abc HTTP/1.1
```

must get:

```
HTTP/1.1 200 OK\r\nContent-Type: text/plain\r\nContent-Length: 3\r\n\r\nabc
```

`/` must still give `200`, and other paths must still give `404`.

## The big picture

```
 Client (curl)                          My server (port 4221)
      |                                         |
      |  GET /echo/abc  ──────────────────────> |  parse_request() -> target "/echo/abc"
      |                                         |  startswith("/echo/")? yes
      |                                         |  removeprefix("/echo/") -> "abc"
      |                                         |  Response(200, body="abc")
      |  <───────────────────────────────────── |  bytes(response):
      |   HTTP/1.1 200 OK\r\n                   |    status line
      |   Content-Type: text/plain\r\n          |    headers (calculated by Response)
      |   Content-Length: 3\r\n                 |
      |   \r\n                                  |    empty line
      |   abc                                   |    body
```

My server now has 3 **routes**:

| Path | Response |
|---|---|
| `/` | `200`, empty body |
| `/echo/{str}` | `200`, body = `{str}` |
| anything else | `404`, empty body |

## What I learned

### HTTP

- A full response has 4 parts, in this order:

  ```
  HTTP/1.1 200 OK\r\n             <- status line
  Content-Type: text/plain\r\n    <- headers, each one ends with \r\n
  Content-Length: 3\r\n
  \r\n                            <- empty line: "no more headers"
  abc                             <- body
  ```

- The **body** is the content: a string, a web page, a file, anything that
  can be bytes.
- **`Content-Type`** says the format of the body. `text/plain` = plain text.
  (Other examples: `text/html`, `application/json`.)
- **`Content-Length`** says the size of the body **in bytes**. The client uses
  it to know **when the body ends**. Without it, the client doesn't know how
  many bytes to wait for.
- An **endpoint** (or **route**) is a path the server knows how to answer,
  like `/echo/{str}`. `{str}` means "any string goes here".
- Sending `Content-Length: 0` for an empty body is valid, and it's good practice.

### Python

- **`str.startswith(prefix)`** checks the beginning of a string.
  **`str.removeprefix(prefix)`** removes it (Python 3.9+):

  ```python
  "/echo/abc".startswith("/echo/")     # True
  "/echo/abc".removeprefix("/echo/")   # "abc"
  ```

- **`elif`** adds more cases to an `if`. **Order matters**: check the exact
  match (`== "/"`) first, then the prefixes (`startswith`).
- **Default parameter values** keep old calls working:
  `Response(200)` still works after I added `body` and `content_type`.

  ```python
  def __init__(self, status_code: int, body: str = "", content_type: str = "text/plain"):
  ```

- ⚠️ **The mutable default trap**: never use `{}` or `[]` as a default value.
  Python creates the default **only once**, so every call shares the same
  dict or list:

  ```python
  def add_item(item, items=[]):   # ❌ the same list on every call
      items.append(item)
      return items

  add_item("a")   # ['a']
  add_item("b")   # ['a', 'b']  <- surprise!
  ```

  The fix is `None`:

  ```python
  def add_item(item, items=None):
      if items is None:
          items = []
  ```

  Strings (`""`, `"text/plain"`) are **immutable** (they can't change), so they
  are safe as defaults.
- **`dict.items()`** gives `(key, value)` pairs, so I can unpack them in a loop:

  ```python
  for name, value in headers.items():
      ...
  ```

- **`sep.join(list)`** joins strings, with `sep` **between** them, **not after
  the last one**:

  ```python
  "-".join(["a", "b", "c"])   # "a-b-c"   <- no "-" at the end
  ```

  This caused my bug (see below).
- **Characters vs bytes**: `len()` of a `str` counts characters, `len()` of
  `bytes` counts bytes. They're different for non-ASCII letters:

  ```python
  len("café")            # 4 characters
  len("café".encode())   # 5 bytes ("é" is 2 bytes in UTF-8)
  ```

  `Content-Length` is in bytes, so I use `len(self.body.encode())`.
- **Header values are text**, so `str(len(...))`. The type hint
  `dict[str, str]` must tell the truth: an `int` inside breaks it.
- **`f"{CRLF}"` is the same as `CRLF`**: no f-string needed for one variable.
- **Long function signatures**: one parameter per line, trailing comma, and
  `):` at the same level as `def`:

  ```python
  def __init__(
          self,
          status_code: int,
          body: str = "",
  ):
  ```

- **`print()` output is buffered** when it goes to a file (not the terminal):
  Python keeps it in memory and writes it later. If the program is killed, it
  can be lost. And remove debug `print()`s before submitting.

### Design

- **Who calculates `Content-Length`?** `Response` does it by itself, from the
  body. `main.py` only gives the body, so it **can't send a wrong length** by
  mistake.
- `main.py` decides **what** to answer (the route). `Response` knows **how** to
  build the HTTP text.

### Tools

- `curl -i URL` shows the response headers and the body.
- `curl -s URL` shows only the body.
- `nc` (netcat) sends a raw request and shows the raw response. With
  `sed -n l` I can see the hidden `\r` characters (`$` = end of line):

  ```sh
  printf "GET /echo/abc HTTP/1.1\r\n\r\n" | nc -w 2 localhost 4221 | sed -n l
  ```

### Git

- `codecrafters submit` tests the code it **commits and pushes**. If I don't
  commit my changes first, it may test old code.

## Problems / questions I had

- **curl didn't show the body `abc`.**
  The raw response showed the empty line was missing:

  ```
  Expected                       My server
  Content-Length: 3\r$           Content-Length: 3\r$
  \r$                <- missing
  abc                            abc
  ```

  `CRLF.join(headers)` puts CRLF only **between** headers, so the last header
  had no CRLF of its own. The one `{CRLF}` after the headers only ended the last
  header line, and nothing added the empty line. curl read `abc` as one more
  header. Fix: one more `{CRLF}`:

  ```python
  f"{status_line}{CRLF}{headers_line}{CRLF}{CRLF}{self.body}"
  ```

  This also broke `/` and the `404` (no empty line there either), so stages 1
  and 2 would have failed too.
  Lesson: a comment that doesn't match the code ("second CRLF") can be a hint
  for where the bug is.
- **My first submit tested the wrong code.**
  The `codecrafters submit` commit was **empty**: my stage 3 code was not
  committed, so the tester ran my stage 2 code. Fix: commit first, then submit.
- **A debug `print()` didn't appear in the log.**
  The output was buffered and lost when the server was stopped. (And I removed
  the `print()` anyway.)

## Key code

`app/response.py`

```python
class Response:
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
        self.headers = {
            "Content-Type": self.content_type,
            "Content-Length": str(len(self.body.encode())),
        }

    def __bytes__(self) -> bytes:
        status_line = f"{self.http_version} {self.status_code} {self.reason_phrase}"

        headers = []
        for header, value in self.headers.items():
            headers.append(f"{header}: {value}")
        headers_line = CRLF.join(headers)

        response_str = f"{status_line}{CRLF}{headers_line}{CRLF}{CRLF}{self.body}"

        return response_str.encode()
```

`app/main.py`

```python
if request.target == "/":
    response = Response(status_code=200)
elif request.target.startswith("/echo/"):
    body = request.target.removeprefix("/echo/")
    response = Response(status_code=200, body=body)
else:
    response = Response(status_code=404)

client_socket.sendall(bytes(response))
```

## Test it

```sh
./your_program.sh                           # terminal 1
curl -i http://localhost:4221/echo/abc      # 200, Content-Length: 3, body "abc"
curl -i http://localhost:4221/echo/café     # Content-Length: 5 (bytes, not 4)
curl -i http://localhost:4221/              # still 200
curl -i http://localhost:4221/abcdefg       # still 404
```

## Limits for now

- `CRLF.join()` + an extra `{CRLF}` only works with **at least one header**.
  With zero headers, the body would start with an extra `\r\n`. (Today there are
  always 2 headers.) If each header line ended with its own CRLF, it would work
  for any number of headers.
- The headers are calculated **once**, in `__init__`. If `response.body`
  changes later, `Content-Length` will be wrong.
- The body is a `str`. Sending files or images will need `bytes`.
- No **URL decoding**: `/echo/hello%20world` sends back `hello%20world`, not
  `hello world`.
- From earlier stages: one client at a time, `recv(1024)` reads only once, and
  any error inside the loop stops the whole server.
