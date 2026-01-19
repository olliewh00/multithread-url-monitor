import time 
import requests
import csv
import os 
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor

URLS = [
    "https://www.google.com",
    "https://www.github.com",
    "https://www.facebook.com",
    "https://httpsstat.us/404",
    "https://httpsstat.us/500"
]

CHECK_interval = 10
MAX_workers = 5


def check_site(url):
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S') # Add this line
    try:
        start = time.time()
        response = requests.get(url, timeout=10)
        duration = (time.time() - start) * 1000 # Convert to ms
        return timestamp, url, "UP" if response.status_code < 400 else "DOWN", f"{duration:.2f}ms"
    except Exception as e:
        return timestamp, url, "ERROR", "0ms"

def save_to_csv(results):
    # This ensures the CSV always has the right structure
    with open("results.csv", "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerows(results)
def main():
    print(f"Starting URL monitor with {len(URLS)} URLs...")
    while True:
        with ThreadPoolExecutor(max_workers=MAX_workers) as executor:
            results = executor.map(check_site, URLS)
        save_to_csv(results)
        print(f"Checked {len(URLS)} URLs at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        time.sleep(CHECK_interval)

if __name__ == "__main__":
    print(f"Monitoring {len(URLS)} URLs every {CHECK_interval} seconds...")
    try:
        main()
    except KeyboardInterrupt:
        print("\nMonitor stopped by user.")