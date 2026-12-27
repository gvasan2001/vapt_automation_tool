import requests
import os

SECURITY_HEADERS = [
    "Content-Security-Policy",
    "X-Frame-Options",
    "Strict-Transport-Security",
    "X-Content-Type-Options",
]


filepath = os.path.join("/home/gv2001/Desktop/python_projects/Wellness_and_fitness","url.txt")

if os.path.isfile(filepath):
    with open(filepath , "r",encoding="utf-8") as f:
        for url in f:
            try:
                r = requests.get(url, timeout=5)
                print(f"\n[+] {url} (Status: {r.status_code})")
                for header in SECURITY_HEADERS:
                    value = r.headers.get(header, "MISSING [!]")
                    print(f"    {header}: {value}")
            except requests.RequestException as e:
                print(f"\n[-] {url} failed: {e}")

else:
    print("file not found.")
