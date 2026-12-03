import requests
import time

URL = "http://vulnbank.org/graphql"
TOKEN = "YOUR_JWT_HERE"

headers = {
    "Content-Type": "application/json",
    "Authorization": f"Bearer {TOKEN}"
}

def build_query(n):
    aliases = "\n".join(
        f'  a{i}: transactionSummary(limit: 50) {{ totalTransactions totalVolume }}'
        for i in range(n)
    )
    return f"query {{\n{aliases}\n}}"

for n in [10, 50, 100, 500, 1000]:
    query = build_query(n)
    start = time.time()
    try:
        resp = requests.post(URL, json={"query": query}, headers=headers, timeout=30)
        elapsed = time.time() - start
        print(f"n={n:5d}  status={resp.status_code}  time={elapsed:.2f}s  len={len(resp.text)}")
    except requests.exceptions.Timeout:
        print(f"n={n:5d}  TIMED OUT (>30s)")