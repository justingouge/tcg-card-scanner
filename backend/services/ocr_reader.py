import easyocr

reader = easyocr.Reader(["en"], gpu=True)


def read_card_text(image_path):
    try:
        result = reader.readtext(image_path)
        text = []
        for detection in result:
            if isinstance(detection, (list, tuple)) and len(detection) >= 2:
                text.append(detection[1]) 
        return text
    except Exception as e:
        print(f"OCR error: {e}")
        return []


def parse_card_code(text, game="Yu-Gi-Oh!"):
    # Placeholder for card code parsing logic
    set_code = None
    card_number = None

    if game == "Yu-Gi-Oh!":
        for piece in text:
            if "-" in piece:
                parts = piece.split("-")

                set_code = parts[0]
                card_number = parts[1]

    return set_code, card_number
