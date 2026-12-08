# Glossary

[← Back to index](README.md)

Short definitions in simple words. Added as I learn them in each stage.

## HTTP

| Term | Meaning | Stage |
|---|---|---|
| **HTTP** | The rules (protocol) that browsers and servers use to talk. It's text. | 1 |
| **Request** | The message the client sends to the server. | 1 |
| **Response** | The message the server sends back to the client. | 1 |
| **Status line** | First line of a response, e.g. `HTTP/1.1 200 OK`. | 1 |
| **Status code** | Number that says the result: `200` OK, `404` Not Found. | 1 |
| **Reason phrase** | Short text after the status code, e.g. `OK`. | 1 |
| **Header** | Extra information line, e.g. `Content-Type: text/plain`. | 1 |
| **Body** | The main content of a message (optional). | 1 |
| **CRLF** | `\r\n`, the line ending in HTTP. CR = carriage return, LF = line feed. | 1 |
| **Request line** | First line of a request, e.g. `GET /index.html HTTP/1.1`. | 2 |
| **HTTP method** | What the client wants to do, e.g. `GET` ("give me"). | 2 |
| **Request target** | The second piece of the request line. Usually the URL path. | 2 |
| **URL path** | The part of the URL after the host, e.g. `/index.html`. `/` if empty. | 2 |
| **Origin form** | The request target written as a URL path. The most common format. | 2 |
| **404 Not Found** | Status code for "this path doesn't exist". | 2 |
| **400 Bad Request** | Status code for "your request is broken". Not the same as 404! | 2 |

## Networking

| Term | Meaning | Stage |
|---|---|---|
| **Socket** | A connection point between two programs, like a phone line. | 1 |
| **Port** | A number that identifies a "door" on a computer (4221 here). | 1 |
| **Client** | The program that starts the connection (e.g. curl, a browser). | 1 |
| **Server** | The program that waits for connections and answers. | 1 |
| **Connection** | One link between a client and the server. Each `curl` opens a new one. | 2 |
| **`recv()`** | Waits for data from a socket and returns it as bytes. `b""` = client closed. | 2 |

## Python

| Term | Meaning | Stage |
|---|---|---|
| **bytes** | Raw data. Sockets send and receive bytes, not `str`. | 1 |
| **`.encode()`** | Converts a `str` to `bytes`. | 1 |
| **Unpacking** | `a, b = func()` assigns several values at once. | 1 |
| **`_`** | A variable name for a value you don't need. | 1 |
| **Context manager (`with`)** | Opens something and closes it automatically at the end of the block. | 1 |
| **Constant** | A value that never changes. Written in UPPERCASE: `CRLF`. | 1 |
| **PEP 8** | The official Python style guide. | 1 |
| **`.decode()`** | Converts `bytes` to a `str`. The opposite of `.encode()`. | 2 |
| **`.split(sep)`** | Cuts a string into a list at each `sep`: `"a,b".split(",")` → `['a', 'b']`. | 2 |
| **Truthiness** | Empty values (`b""`, `""`, `[]`, `0`, `None`) count as false in `if`. | 2 |
| **`continue`** | Jumps to the next iteration of a loop. | 2 |
| **Module** | A `.py` file you can import from, e.g. `from app.request import parse_request`. | 2 |
| **Type hint** | Notes the expected type: `lines: list[str]`. Python doesn't enforce it. | 2 |
| **Keyword argument** | Passing an argument by name: `Request(target="/")`. | 2 |
| **Name mangling** | `__name` in a class is renamed to `_Class__name`. Use `_name` for "internal". | 2 |
| **Trailing comma** | A comma after the last item in a multi-line list or call. Cleaner diffs. | 2 |
| **`@dataclass`** | A decorator that writes `__init__` for classes that only hold data. (To try later.) | 2 |
| **Special (dunder) method** | A method like `__init__` or `__bytes__`. Python calls it for you. | 2 |
| **`__bytes__`** | Special method called by `bytes(obj)`. Returns the object as bytes. | 2 |
| **`KeyError`** | Error when you look up a dict key that doesn't exist. | 2 |
| **Conditional expression** | One-line `if`: `x = "a" if ok else "b"`. | 2 |
| **`HTTPStatus`** | Standard library list of status codes: `HTTPStatus(404).phrase` → `"Not Found"`. | 2 |
| **Refactor** | Changing how the code is organized without changing what it does. | 2 |
| **Linter** | A tool that finds problems in code, e.g. unused imports (`ruff check`). | 2 |
| **Formatter** | A tool that fixes code style automatically (`ruff format`, `black`). | 2 |

## Git

| Term | Meaning | Stage |
|---|---|---|
| **Untracked file** | A new file git doesn't know yet. Add it with `git add`. | 2 |
| **Imperative mood** | Commit messages written like orders: "add", "fix", not "added". | 2 |
