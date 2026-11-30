import sys


def main() -> None:
     args = sys.argv
     if len(args) != 3:
         print("Error: Incorrect number of arguments.")
         print("Usage: kurl <method> <url>")
         sys.exit(2)

     method = args[1]
     url = args[2]
         
     print(f'Method: {method}')
     print(f'URL: {url}')
    
     
    