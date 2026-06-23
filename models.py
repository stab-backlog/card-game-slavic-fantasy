# Структура данных

from sqlalchemy import Column, Integer, String, JSON, ForeignKey
from database import Base

class CharacterData(Base):
    __tablename__ = "character_data"
    id = Column(Integer, primary_key=True)
    name = Column(String)
    hp = Column(Integer)
    starting_money = Column(Integer)

class CardData(Base):
    __tablename__ = "card_data"
    id = Column(Integer, primary_key=True)
    name = Column(String)
    damage = Column(Integer)
    cost = Column(Integer)

class UpgradeData(Base):
    __tablename__ = "upgrade_data"
    id = Column(Integer, primary_key=True)
    name = Column(String)
    description = Column(String)
    hp_bonus = Column(Integer)

class Match(Base):
    __tablename__ = "matches"
    id = Column(Integer, primary_key=True)
    phase = Column(String, default="WAITING")
    turn_number = Column(Integer, default=1)

class Player(Base):
    __tablename__ = "players"
    id = Column(Integer, primary_key=True)
    match_id = Column(Integer, ForeignKey("matches.id"))
    username = Column(String)
    hp = Column(Integer, default=30)
    currency = Column(Integer, default=0)
    character_id = Column(Integer, nullable=True)
    hand = Column(JSON, default=[])
    deck = Column(JSON, default=[])
    ready = Column(Integer, default=0)
