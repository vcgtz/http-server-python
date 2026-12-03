# Stage 1: Respond with 200

[← Back to index](../README.md)

## Task

When a client connects, send back this exact response:

```
HTTP/1.1 200 OK\r\n\r\n
```

The content of the request can be ignored in this stage.

## The big picture

```
 Client (curl)                         My server (port 4221)
      |                                        |
      |  1. connect  ───────────────────────>  |  accept() returns client_socket
      |  2. request  ───────────────────────>  |  (ignored in this stage)
      |  3. response <───────────────────────  |  sendall(b"HTTP/1.1 200 OK\r\n\r\n")
      |  4. close                              |  `with` closes the socket
```

## What I learned

### HTTP

- HTTP is **text with rules**. A client sends a **request**, and the server sends back a **response**.
- An HTTP response has 3 parts:
  1. **Status line**, for example `HTTP/1.1 200 OK`
  2. **Headers** (zero or more), each one ending with `\r\n`
  3. **Body** (optional)
- The status line has 3 pieces:

  | Piece | Meaning |
  |---|---|
  | `HTTP/1.1` | HTTP version |
  | `200` | **Status code** (200 = OK, 404 = Not Found, ...) |
  | `OK` | **Reason phrase**, a short human-readable text |

- **CRLF** (`\r\n`) is how HTTP ends a line.
- The **empty line** (`\r\n` alone) marks the end of the headers. That's why the
  response has two `\r\n`:

  ```
  HTTP/1.1 200 OK\r\n    <- status line ends
  \r\n                   <- empty line: "no more headers"
                         <- body (empty)
  ```

  Without the empty line, the client keeps waiting for more headers.

### Sockets

- A **socket** is like a phone line between two programs.
- A **port** (4221 here) is like a door number on the computer. Clients connect to that door.
- `socket.create_server(...)` creates the server socket (the "front door").
- `server_socket.accept()` **waits** until a client connects. It returns two things:
  - a **new socket** to talk to that specific client
  - the client's address
- The server socket only receives new connections. To talk to a client, use the
  socket returned by `accept()`.

### Python

- **Unpacking**: `a, b = func()` takes two returned values at once.
  `_` is used for a value I don't need: `client_socket, _ = server_socket.accept()`.
- **bytes vs str**: sockets send **bytes**, not strings.
  - `"text".encode()` turns a `str` into `bytes`
  - `b"text"` is a bytes literal
  - Passing a `str` to `sendall()` raises a `TypeError`.
- **`sendall()` vs `send()`**: `send()` might send only part of the data.
  `sendall()` keeps sending until everything is sent.
- **`with` (context manager)**: it closes things automatically when the block ends,
  even if there's an error. Sockets and files support it.

  ```python
  with open("notes.txt") as f:   # opened
      text = f.read()            # used
  # closed here automatically
  ```

  - I can use `with` with an existing variable: `with client_socket:` (no `as` needed).
  - Nested `with` is fine when the second thing depends on the first
    (the client socket comes from the server socket).
  - `with a, b:` on one line works only when `a` and `b` don't depend on each other.
- **Constants** go in UPPERCASE at the top of the file: `CRLF = "\r\n"`.
- **PEP 8**: inline comments need two spaces before `#`.
- **Good comments** explain **why**, not **what**.

## Problems / questions I had

- **`accept()` returns two values, so how do I use `with`?**
  I can't write `with server_socket.accept() as ...`. Solution: unpack first,
  then `with client_socket:`.
- **Is `with` OK for the server socket?**
  Yes. It stays open while the code is inside the block. Later, the loop that
  accepts many clients will go inside that block.

## Key code

```python
CRLF = "\r\n"

with socket.create_server(("localhost", 4221), reuse_port=True) as server_socket:
    client_socket, _ = server_socket.accept()

    with client_socket:
        response = f"HTTP/1.1 200 OK{CRLF}{CRLF}"
        client_socket.sendall(response.encode())
```

## Test it

```sh
./your_program.sh                 # terminal 1
curl -v http://localhost:4221     # terminal 2 -> look for "< HTTP/1.1 200 OK"
```

## Limits for now

- The server answers **one** client and then the program ends.
- The request is not read. Both will change in later stages.
