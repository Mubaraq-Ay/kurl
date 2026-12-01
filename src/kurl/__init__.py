import json
import sys

from urllib.parse import urlparse
from json.decoder import JSONDecodeError

import httpx


def main() -> None:
     args = sys.argv
     if len(args) != 3:
         print("Error: Incorrect number of arguments.")
         print("Usage: kurl <method> <url>")
         sys.exit(2)
     
     method = args[1].upper()
     url = args[2]

     parsed = urlparse(url)

     supported_schemes = ["http", "https"]

     if parsed.scheme not in supported_schemes:
         print("Unsupported scheme.")
         print(f"Supported schemes: {', '.join(supported_schemes)}")
         sys.exit(2)

     if parsed.hostname is None:
         print("Missing hostname.")
         print("example: http://mubaraq.com")
         sys.exit(2)
         
     methods = ["GET", "POST", "PUT", "PATCH", "DELETE"]

     if method not in methods:
         print('Unsupported method.')
         print(f"Supported methods: {', '.join(methods)}")
         sys.exit(2)
         
     print(f'Method: {method}')
     print(f'URL: {url}')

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

         
     content_type = response.headers.get("content-type", "")
         
     
     print(f'{response.http_version} {response.status_code} {response.reason_phrase}')
     
     for key, value in response.headers.items():
         print(f'{key}: {value}')

     if "application/json" in content_type:
         try:
            print(json.dumps(response.json(), indent=4))

         except json.JSONDecodeError:
            print("Warning: Response contains invalid JSON.")
            print("Displaying original response body:")
            print(response.text)
     else:
         print(response.text)
        


     
    