import os
import requests
from tqdm import tqdm

SAVE_DIR = "dataset_generator/assets/cards"
os.makedirs(SAVE_DIR, exist_ok=True)

def download_file(url, path):
    try:
        r = requests.get(url, timeout=10)
        if r.status_code == 200:
            with open(path, "wb") as f:
                f.write(r.content)
    except:
        pass

# -------- YUGIOH (YGOPRODeck) --------
def download_yugioh(limit=500):
    print("Downloading Yu-Gi-Oh cards...")
    url = "https://db.ygoprodeck.com/api/v7/cardinfo.php"
    data = requests.get(url).json()["data"]

    for i, card in enumerate(tqdm(data[:limit])):
        try:
            img_url = card["card_images"][0]["image_url"]
            path = os.path.join(SAVE_DIR, f"ygo_{i}.jpg")
            download_file(img_url, path)
        except:
            continue

# -------- MTG (Scryfall) --------
def download_mtg(limit=500):
    print("Downloading MTG cards...")
    url = "https://api.scryfall.com/cards/search?q=game:paper"
    count = 0

    while url and count < limit:
        data = requests.get(url).json()

        for card in data["data"]:
            if "image_uris" in card:
                img_url = card["image_uris"]["normal"]
                path = os.path.join(SAVE_DIR, f"mtg_{count}.jpg")
                download_file(img_url, path)
                count += 1

                if count >= limit:
                    break

        url = data.get("next_page", None)

# -------- RUN --------
if __name__ == "__main__":
    download_yugioh(500)
    download_mtg(500)

    print("Done!")