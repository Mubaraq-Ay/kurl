# KURL

KURL is a lightweight command-line HTTP client built with Python and HTTPX. It allows users to send HTTP requests and inspect responses directly from their terminal.

This project was built to explore HTTP, backend fundamentals, Python CLI development and software engineering practices.

## Features

- Supports GET, POST, PUT, PATCH and DELETE requests.
- Case-insensitive HTTP method input.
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

- Python 3.14 or higher (uv can manage the required Python version).
- [uv](https://docs.astral.sh/uv/)
- Git

## Installation

Install KURL directly from GitHub:

```bash
uv tool install git+https://github.com/mubaraq-ay/kurl.git
```

Verify the installation:

```bash
kurl --help
```

If the command is not recognised, run:

```bash
uv tool update-shell
```

Restart your terminal and try again.

## Usage

```bash
kurl <method> <url> [options]
```

### Send a GET request

```bash
kurl GET https://example.com
```

### Send a POST request

```bash
kurl POST https://httpbin.org/post
```

### Send custom headers

```bash
kurl GET https://httpbin.org/headers -H "Accept: application/json" -H "X-Custom: KURL"
```

### Authenticate an API request

```bash
kurl GET https://api.example.com/resource -H "Authorization: Bearer YOUR_TOKEN"
```

### Set a custom timeout

```bash
kurl GET https://example.com --timeout 10
```

The default network inactivity timeout is 5 seconds. Custom timeout values must be finite positive numbers.

### Display help

```bash
kurl --help
```

## Command-Line Options

| Argument | Description |
|---|---|
| `method` | HTTP method to use |
| `url` | Target URL |
| `-H`, `--header` | Custom request header (can be supplied multiple times) |
| `--timeout` | Network inactivity timeout in seconds |
| `-h`, `--help` | Display help information |

## Exit Codes

| Code | Description |
|---|---|
| 0 | HTTP request completed |
| 1 | Network or request error |
| 2 | Invalid user input |

HTTP error responses such as 404 and 500 do not automatically cause a non-zero exit code.

## Updating KURL

```bash
uv tool upgrade kurl
```

## Uninstalling KURL

```bash
uv tool uninstall kurl
```

## Local Development

Clone the repository:

```bash
git clone https://github.com/mubaraq-ay/kurl.git
cd kurl
```

Install the project dependencies:

```bash
uv sync
```

Run KURL locally:

```bash
uv run kurl GET https://example.com
```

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

## Limitations

KURL is designed to be a lightweight educational HTTP client. Custom request bodies, saving responses to files and request history are not currently supported.

## Purpose

KURL was developed as a hands-on learning project to understand how HTTP clients work and gain practical experience building command-line applications from scratch.

## License

[MIT](LICENSE)