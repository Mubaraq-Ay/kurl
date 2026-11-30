import sys
from urllib.parse import urlparse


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
 
     

     




     
    