from backend.database.database import SessionLocal
from backend.db_models.card import Card

def find_card(set_code, number):

    db = SessionLocal()

    card = db.query(Card).filter(
        Card.set_code == set_code,
        Card.collector_number == number
    ).first()

    return card