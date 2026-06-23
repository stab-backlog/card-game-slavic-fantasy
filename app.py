# Запуск приложения

import uvicorn
from starlette.applications import Starlette
from starlette.responses import HTMLResponse, RedirectResponse
from starlette.routing import Route
from starlette.middleware.sessions import SessionMiddleware
from mako.lookup import TemplateLookup

from database import SessionLocal
from models import Match, Player, CardData
from logic import GameController

templates = TemplateLookup(directories=['templates'])


async def index(request):
    return HTMLResponse(templates.get_template("index.mako").render())


async def join(request):
    form = await request.form()
    username = form.get("username")
    db = SessionLocal()

    match = db.query(Match).filter_by(phase="WAITING").first()
    if not match:
        match = Match()
        db.add(match)
        db.flush()

    player = Player(username=username, match_id=match.id)
    db.add(player)
    db.commit()

    request.session["player_id"] = player.id
    return RedirectResponse("/game", status_code=303)


async def game(request):
    p_id = request.session.get("player_id")
    if not p_id:
        return RedirectResponse("/")

    db = SessionLocal()
    try:
        me = db.get(Player, p_id)
        match = db.get(Match, me.match_id)
        opp = db.query(Player).filter(Player.match_id == match.id, Player.id != me.id).first()

        if match.phase == "WAITING" and opp:
            match.phase = "CHAR_SELECT"
            db.commit()

        hand_cards = db.query(CardData).filter(CardData.id.in_(me.hand)).all() if me.hand else []
        options = GameController.get_options(db, match.phase) if not me.ready else []

        return HTMLResponse(templates.get_template("game.mako").render(
            me=me, match=match, opponent=opp, phase=match.phase, options=options, hand_cards=hand_cards
        ))
    except Exception as ex:
        print(f"Ошибка: {ex}")
        return HTMLResponse("Произошла ошибка базы данных", status_code=500)
    finally:
        db.close()


async def action(request):
    db = SessionLocal()
    try:
        p_id = request.session.get("player_id")
        me = db.get(Player, p_id)
        match = db.get(Match, me.match_id)
        form = await request.form()

        choice_id = form.get("choice_id")
        if choice_id:
            GameController.apply_choice(db, me, match, int(choice_id))
        else:
            me.ready = 1
            db.commit()

        opp = db.query(Player).filter(Player.match_id == match.id, Player.id != me.id).first()
        if opp and opp.ready and me.ready:
            GameController.next_phase(db, match)

        return RedirectResponse("/game", status_code=303)
    except Exception as ex:
        db.rollback()
        print(f"Ошибка при сохранении: {ex}")
        return HTMLResponse("Ошибка записи в базу", status_code=500)
    finally:
        db.close()


app = Starlette(debug=True, routes=[
    Route("/", index),
    Route("/join", join, methods=["POST"]),
    Route("/game", game),
    Route("/action", action, methods=["POST"]),
])
app.add_middleware(SessionMiddleware, secret_key="G@me_Secret_99")

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8080)
