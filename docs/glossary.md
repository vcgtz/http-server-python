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

## Networking

| Term | Meaning | Stage |
|---|---|---|
| **Socket** | A connection point between two programs, like a phone line. | 1 |
| **Port** | A number that identifies a "door" on a computer (4221 here). | 1 |
| **Client** | The program that starts the connection (e.g. curl, a browser). | 1 |
| **Server** | The program that waits for connections and answers. | 1 |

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
