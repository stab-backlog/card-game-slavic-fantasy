import argparse

import uvicorn
from starlette.applications import Starlette
from starlette.requests import Request
from starlette.responses import HTMLResponse, RedirectResponse
from starlette.routing import Route
from starlette import status

from mako.template import Template

usernames = []


async def start_page(request: Request):
    template = Template("""
    <!doctype html>
    <head>
        <title>Game Start</title>
    </head>
    <body>
        <div class="box">
            <h2>Username</h2>
            <form action="/play" method="post">
                <input type="text" name="username" placeholder="Username" required>
                <button type="submit">play</button>
            </form>
        </div>
    </body>
    </html>
    """)
    return HTMLResponse(template.render())


async def play_page(request: Request):
    form = await request.form()
    username = (form.get("username") or "").strip()

    if username and username not in usernames:
        usernames.append(username)

    template = Template("""
    <!doctype html>
    <head>
        <title>Players</title>
    </head>
    <body>
        <div>
            <h1>Hello, ${username | h}!</h1>
            <h3>Подключенные Username:</h3>
            <ul>
            % for item in usernames:
                <li>${item | h}</li>
            % endfor
            </ul>

            <form action="/disconnect" method="post">
                <input type="hidden" name="username" value="${username | h}">
                <button type="submit">disconnect</button>
            </form>
        </div>
    </body>
    </html>
    """)
    return HTMLResponse(template.render(username=username, usernames=usernames))


async def disconnect_page(request: Request):
    form = await request.form()
    username = (form.get("username") or "").strip()

    if username in usernames:
        usernames.remove(username)

    return RedirectResponse(url="/", status_code=status.HTTP_303_SEE_OTHER)


def create_app() -> Starlette:
    return Starlette(
        routes=[
            Route("/", start_page, methods=["GET"]),
            Route("/play", play_page, methods=["POST"]),
            Route("/disconnect", disconnect_page, methods=["POST"]),
        ]
    )


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--port", type=int, default=8080)
    args = parser.parse_args()

    app = create_app()
    uvicorn.run(app, host="0.0.0.0", port=args.port)


if __name__ == "__main__":
    main()
