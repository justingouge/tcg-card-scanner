import os
import requests
from tqdm import tqdm

SAVE_DIR = "../assets/backgrounds"
os.makedirs(SAVE_DIR, exist_ok=True)

# Free Unsplash source endpoint (no API key needed)
URLS = [
    "https://source.unsplash.com/1600x900/?wood,table",
    "https://source.unsplash.com/1600x900/?desk",
    "https://source.unsplash.com/1600x900/?playmat",
]

def download_backgrounds(count=30):
    print("Downloading backgrounds...")

    for i in tqdm(range(count)):
        url = URLS[i % len(URLS)]
        try:
            r = requests.get(url, timeout=10)
            if r.status_code == 200:
                path = os.path.join(SAVE_DIR, f"bg_{i}.jpg")
                with open(path, "wb") as f:
                    f.write(r.content)
        except:
            pass

if __name__ == "__main__":
    download_backgrounds(30)
    print("Done!")