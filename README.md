# KURL

KURL is a lightweight command-line HTTP client built with Python and HTTPX. It allows users to send HTTP requests and inspect responses directly from the terminal.

This project was built to explore HTTP, backend fundamentals, Python CLI development and software engineering practices.

## Features

- Supports GET, POST, PUT, PATCH and DELETE requests.
- Custom HTTP request headers.
- Configurable request timeout.
- HTTP status and response header display.
- Formatted JSON responses.
- Invalid JSON recovery.
- URL and argument validation.
- Network error handling.
- Built-in help command.

## Technologies

- Python
- HTTPX
- Argparse
- uv

## Requirements

- Python 3.14 or higher
- uv

## Installation

Clone this repository, navigate into the project directory and install the dependencies:

```bash
uv sync
```

## Usage

```bash
uv run kurl <method> <url> [options]
```

### Send a GET request

```bash
uv run kurl GET https://example.com
```

### Send a POST request

```bash
uv run kurl POST https://httpbin.org/post
```

### Send custom headers

```bash
uv run kurl GET https://httpbin.org/headers -H "Accept: application/json" -H "X-Custom: KURL"
```

### Set a custom timeout

```bash
uv run kurl GET https://example.com --timeout 10
```

The default timeout is 5 seconds.

### Display help

```bash
uv run kurl --help
```

## Exit Codes

| Code | Description |
|---|---|
| 0 | HTTP request completed successfully |
| 1 | Network or request error |
| 2 | Invalid user input |

HTTP error responses such as 404 and 500 do not automatically cause a non-zero exit code.

## Limitations

KURL is designed to be a lightweight educational HTTP client. Sending custom request bodies, saving responses to files and request history are not currently supported.

## Project Structure

```text
kurl/
├── src/
│   └── kurl/
│       └── __init__.py
├── .gitignore
├── pyproject.toml
├── uv.lock
└── README.md
```

## Purpose

KURL was developed as a hands-on learning project to understand how HTTP clients work and gain practical experience building command-line applications from scratch.