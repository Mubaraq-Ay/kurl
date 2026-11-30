import sys


def main() -> None:
     args = sys.argv
     if len(args) != 3:
         print("Error: Incorrect number of arguments.")
         print("Usage: kurl <method> <url>")
         sys.exit(2)
     
     method = args[1].upper()
     url = args[2]

     methods = ["GET", "POST", "PUT", "PATCH", "DELETE"]

     if method not in methods:
         print('Unsupported method.')
         print(f"Supported methods: {', '.join(methods)}")
         sys.exit(2)
         
     print(f'Method: {method}')
     print(f'URL: {url}')

     




     
    