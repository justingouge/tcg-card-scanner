from charset_normalizer import detect
from sqlalchemy import Column, Integer, String, Float, ForeignKey
from ..database.database import Base

class ScanResult(Base):
    __tablename__ = "scan_results"

    id = Column(Integer, primary_key=True)
    scan_id = Column(String, ForeignKey("scans.id"), nullable=False)  # unique identifier for each scan session
    store_id = Column(Integer)
    crop_path = Column(String)
    external_card_id = Column(String)   # from API
    game = Column(String)
    name = Column(String)
    set_code = Column(String)
    card_number = Column(String)
    rarity = Column(String)
    condition = Column(String)
    detection_confidence = Column(Float)
    game_confidence = Column(Float)
    #confidence = Column(Float)