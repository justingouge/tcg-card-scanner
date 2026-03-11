from charset_normalizer import detect
from fastapi import APIRouter, UploadFile
from services.card_detector import detect_cards

router = APIRouter()


@router.get("/")
def scan_root():
    return {"message": "Scan endpoint"}


@router.post("/scan")
async def scan_cards(file: UploadFile):
    contents = await file.read()
    cards = detect_cards(contents)
    return {"cards": cards}
