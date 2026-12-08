# Learning Notes: Build Your Own HTTP Server (Python)

My notes for the CodeCrafters "Build Your Own HTTP Server" challenge:
what I did in each stage, what I learned, and why.

## How these docs are organized

| File / folder | What it has |
|---|---|
| [`stages/`](stages/) | One file per stage: the task, what I learned, problems, key code |
| [`glossary.md`](glossary.md) | Short definitions of the words and concepts (HTTP, sockets, Python) |

## Stages

| # | Stage | Main topics |
|---|---|---|
| 1 | [Respond with 200](stages/01-respond-with-200.md) | HTTP response, CRLF, sockets, `accept()`, bytes, `with` |
| 2 | [Extract URL path](stages/02-extract-url-path.md) | HTTP request, request line, 404, `recv()`, `decode()`, `split()`, loop, modules, `Response` class, `__bytes__` |
| 3 | [Respond with body](stages/03-respond-with-body.md) | Body, `Content-Type`, `Content-Length` (bytes), routes, `startswith()`, `removeprefix()`, `join()`, mutable defaults |

## How to run and test

```sh
./your_program.sh                 # terminal 1: start the server
curl -v http://localhost:4221     # terminal 2: send a request
codecrafters submit               # run the official tests for the current stage
```
