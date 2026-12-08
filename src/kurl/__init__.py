import json
import sys

from urllib.parse import urlparse

import httpx

# parse arguments
def parse_arguments() -> tuple[str, str]:
    args = sys.argv
    if len(args) != 3:
        print("Error: Incorrect number of arguments.")
        print("Usage: kurl <method> <url>")
        sys.exit(2)
    method = args[1].upper()
    url = args[2]

    supported_methods = ["GET", "POST", "PUT", "PATCH", "DELETE"]

    if method not in supported_methods:
         print('Unsupported method.')
         print(f"Supported methods: {', '.join(supported_methods)}")
         sys.exit(2)
         
    return method, url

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
def send_request(method: str, url: str) -> httpx.Response:
    try:
      response = httpx.request(method, url)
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
        
def main() -> None:
    method, url = parse_arguments()
    validate_url(url)
    response = send_request(method, url)
    display_response(response)

   
