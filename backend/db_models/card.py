from sqlalchemy import Column, Integer, String
from ..database.database import Base

class Card(Base):
    __tablename__ = "cards"

    id = Column(Integer, primary_key=True)

    external_id = Column(String, index=True)
    game = Column(String)

    name = Column(String)