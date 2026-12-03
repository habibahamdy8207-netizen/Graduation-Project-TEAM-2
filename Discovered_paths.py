
import requests
import sys
from urllib.parse import urljoin

def load_wordlist(filename):

    with open(filename, "r") as file:
        return [
            line.strip()
            for line in file
            if line.strip() and not line.startswith("#")
        ]


def scan(target, wordlist):

    print("\n[*] Starting Sensitive Files Scanner")
    print(f"[*] Target: {target}\n")

    for path in wordlist:

        url = urljoin(target.rstrip("/") + "/", path.lstrip("/"))

        try:
            response = requests.get(
                url,
                timeout=5,
                allow_redirects=False
            )

            status = response.status_code

            if status == 200:
                print(f"[+] FOUND: {url} [200]")

            elif status == 403:
                print(f"[!] FORBIDDEN: {url} [403]")

            elif status == 404:
                print(f"[-] NOT FOUND: {url} [404]")

            else:
                print(f"[?] STATUS {status}: {url}")

        except requests.RequestException as error:
            print(f"[ERROR] {url}: {error}")


if __name__ == "__main__":

    if len(sys.argv) != 3:
        print("Usage: python scanner.py <URL> <WORDLIST>")
        sys.exit(1)

    target = sys.argv[1]
    filename = sys.argv[2]

    try:
        wordlist = load_wordlist(filename)
        scan(target, wordlist)

    except FileNotFoundError:
        print("[ERROR] Wordlist file not found!")
