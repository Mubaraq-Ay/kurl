import json
import sys
import argparse
import math

from urllib.parse import urlparse

import httpx

# parse arguments
def parse_arguments() -> tuple[str, str, float, list[str]]:
    parser = argparse.ArgumentParser(
        prog="kurl",
        description="A lightweight command-line http client."
    )

    parser.add_argument("method", choices=["GET", "PUT", "POST", "PATCH", "DELETE"], type=str.upper)
    parser.add_argument("url", help="The URL to send the request to.")
    parser.add_argument("--timeout", type=float, default=5.0)
    parser.add_argument("--header", "-H", default=[], action="append")

    
    args = parser.parse_args()
    

    if args.timeout <= 0 or not math.isfinite(args.timeout):
       parser.error("timeout must be a finite positive number.")
     
    return args.method, args.url, args.timeout, args.header

# validate url
def validate_url(url: str) -> None:
    try:
         parsed_url = urlparse(url)
    except ValueError:
         print("Error: Malformed URL")
         print("Please provide a valid HTTP or HTTPS URL.")
         sys.exit(2)
         
    supported_schemes = ["http", "https"]

    if parsed_url.scheme not in supported_schemes:
         print("Unsupported scheme.")
         print(f"Supported schemes: {', '.join(supported_schemes)}")
         sys.exit(2)

    if parsed_url.hostname is None:
         print("Missing hostname.")
         print("example: http://mubaraq.com")
         sys.exit(2)

#send request
def send_request(method: str, url: str, timeout: float, headers: dict[str, str]) -> httpx.Response:
    try:
      response = httpx.request(method, url, timeout=timeout, headers=headers)
    except httpx.ConnectError:
         print("Unable to connect to the server.")
         print("Check your internet connection or request URL.")
         sys.exit(1)
    except httpx.TimeoutException:
         print("Error: Request timed out.")
         print("Please try again later.")
         sys.exit(1)
    except httpx.RequestError as error:
         print(f"Error: {error}")
         print("Try again")
         sys.exit(1)
    except httpx.InvalidURL:
         print("Error: Invalid URL")
         print("Input a valid URL e.g.(https://mubaraq.com)")
         sys.exit(2)
    return response

def display_response(response: httpx.Response) -> None:
    content_type = response.headers.get("content-type", "")
         
    print()
    print(f'{response.http_version} {response.status_code} {response.reason_phrase}')
     
    for key, value in response.headers.items():
         print(f'{key}: {value}')

    print()
     
    if "application/json" in content_type:
         try:
            print(json.dumps(response.json(), indent=4))

         except json.JSONDecodeError:
            print("Warning: Response contains invalid JSON.")
            print("Displaying original response body:")
            print(response.text)
    else:
         print(response.text)

def parse_headers(headers: list[str]) -> dict[str, str]:
    result = {}
    
    for header in headers:
        if ":" not in header:
            print("Error: Invalid header format.")
            print("Expected format: Name: Value")
            sys.exit(2)
        
        name, value = header.split(":", 1)
        

        if not name.strip():
            print("Error: Header name cannot be empty.")
            sys.exit(2)

        result[name.strip().lower()] = value.strip()
        

    return result
    
def main() -> None:
    method, url, timeout, header = parse_arguments()
    validate_url(url)
    headers = parse_headers(header)
    response = send_request(method, url, timeout=timeout, headers=headers)
    display_response(response)

   
