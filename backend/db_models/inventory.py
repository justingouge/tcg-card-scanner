from sqlalchemy import Column, Integer, String, ForeignKey
from ..database.database import Base

class Inventory(Base):
    __tablename__ = "inventory"

    id = Column(Integer, primary_key=True)

    store_id = Column(Integer)

    external_card_id = Column(String)   # from API
    set_code = Column(String)

    rarity = Column(String)
    condition = Column(String)

    quantity = Column(Integer)
    price = Column(Integer)