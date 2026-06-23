#

import random
from models import CharacterData, CardData, UpgradeData, Player, Match


class GameController:
    PHASES = ["WAITING", "CHAR_SELECT", "HAND", "COMBAT", "UPGRADE"]

    @staticmethod
    def get_options(db, phase):
        if phase == "CHAR_SELECT":
            return db.query(CharacterData).all()
        if phase == "UPGRADE":
            return db.query(UpgradeData).all()
        return []

    @staticmethod
    def next_phase(db, match):
        current_idx = GameController.PHASES.index(match.phase)
        if current_idx < len(GameController.PHASES) - 1:
            match.phase = GameController.PHASES[current_idx + 1]
        else:
            match.phase = "HAND"
            match.turn_number += 1

        for p in db.query(Player).filter_by(match_id=match.id).all():
            p.ready = 0
        db.commit()

    @staticmethod
    def apply_choice(db, player, match, choice_id):
        if match.phase == "CHAR_SELECT":
            char = db.get(CharacterData, choice_id)
            player.character_id, player.hp, player.currency = char.id, char.hp, char.starting_money
            all_cards = db.query(CardData).all()
            player.deck = [c.id for c in all_cards]
            player.hand = random.sample(player.deck, 3)
        elif match.phase == "UPGRADE":
            upg = db.get(UpgradeData, choice_id)
            player.hp += upg.hp_bonus
        player.ready = 1
        db.commit()
