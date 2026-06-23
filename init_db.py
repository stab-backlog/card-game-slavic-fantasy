# Инициализация БД

from database import Base, engine, SessionLocal
from models import CharacterData, CardData, UpgradeData


def init():
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)
    db = SessionLocal()

    db.add_all([
        CharacterData(name="Воин", hp=60, starting_money=10),
        CharacterData(name="Лучник", hp=40, starting_money=20),
        CharacterData(name="Хе-хе", hp=1000, starting_money=1000),
        CardData(name="Меч", damage=10, cost=2),
        CardData(name="Лук", damage=8, cost=1),
        CardData(name="Клевер", damage=100, cost=500),
        UpgradeData(name="Броня", description="+20 HP", hp_bonus=20),
        UpgradeData(name="Зелье", description="+10 HP", hp_bonus=10),
        UpgradeData(name="Ай", description="-50 HP", hp_bonus=-50),
    ])
    db.commit()


if __name__ == "__main__":
    init()
