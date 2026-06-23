<%inherit file="base.mako"/>

<%block name="title">В бою: ${me.username}</%block>

<%block name="extra_head">
    <meta http-equiv="refresh" content="3">
    <style>
        .header { background: #1f1f1f; padding: 15px; display: flex; justify-content: space-around; border-bottom: 2px solid #333; }
        .main-layout { display: grid; grid-template-columns: 250px 1fr 250px; gap: 20px; padding: 20px; height: calc(100vh - 80px); }
        .panel { background: #1e1e1e; border-radius: 8px; padding: 15px; border: 1px solid #333; }
        .board { background: #181818; border-radius: 8px; padding: 20px; text-align: center; display: flex; flex-direction: column; }

        .card {
            display: inline-block; width: 130px; height: 180px;
            background: linear-gradient(135deg, #eee 0%, #ccc 100%);
            color: #111; margin: 10px; border-radius: 10px;
            padding: 10px; vertical-align: top; position: relative;
            box-shadow: 0 5px 15px rgba(0,0,0,0.3);
        }
        .card b { display: block; border-bottom: 1px solid #999; margin-bottom: 10px; font-size: 14px; }

        .hp-bar { color: #ff4757; font-size: 1.2em; font-weight: bold; }
        .currency { color: #ffa502; font-size: 1.2em; font-weight: bold; }
        .status-ready { color: #2ed573; }
        .status-wait { color: #eccc68; }
    </style>
</%block>

<div class="header">
    <div>Ник: <b>${me.username}</b></div>
    <div>Фаза: <b style="color: #1e90ff;">${phase}</b></div>
    <div>Ход: <b>${match.turn_number}</b></div>
</div>

<div class="main-layout">
    <!-- Левая панель: Противник -->
    <div class="panel">
        <h3>Противник</h3>
        % if opponent:
            <p>Имя: ${opponent.username}</p>
            <p>HP: <span class="hp-bar">${opponent.hp}</span></p>
            <p>Статус:
                <span class="${'status-ready' if opponent.ready else 'status-wait'}">
                    ${"ГОТОВ" if opponent.ready else "Думает..."}
                </span>
            </p>
        % else:
            <p>Ожидание игрока...</p>
        % endif
    </div>

    <!-- Центр: Игровое поле -->
    <div class="board">
        % if not me.ready:
            % if phase == "CHAR_SELECT":
                <h2>Выберите персонажа</h2>
                % for opt in options:
                    <form method="post" action="/action" style="display:inline;">
                        <input type="hidden" name="choice_id" value="${opt.id}">
                        <button class="card">
                            <b>${opt.name}</b>
                            <p>HP: ${opt.hp}</p>
                            <p>Золото: ${opt.starting_money}</p>
                        </button>
                    </form>
                % endfor

            % elif phase == "HAND":
                <h2>Ваша рука</h2>
                <div style="flex-grow: 1;">
                    % for card in hand_cards:
                        <div class="card">
                            <b>${card.name}</b>
                            <p>Урон: ${card.damage}</p>
                            <p>Очки: ${card.cost}</p>
                        </div>
                    % endfor
                </div>
                <form method="post" action="/action">
                    <button name="action" value="ready" class="btn" style="background: #e67e22;">Завершить подготовку</button>
                </form>

            % elif phase == "UPGRADE":
                <h2>Время улучшений</h2>
                % for opt in options:
                    <form method="post" action="/action" style="display:inline;">
                        <input type="hidden" name="choice_id" value="${opt.id}">
                        <button class="card">
                            <b>${opt.name}</b>
                            <p style="font-size: 11px;">${opt.description}</p>
                        </button>
                    </form>
                % endfor
            % endif
        % else:
            <div style="margin-top: 100px;">
                <h2 class="status-wait">Ожидаем хода противника...</h2>
                <p>Вы зафиксировали свой выбор. Игра продолжится автоматически.</p>
            </div>
        % endif
    </div>

    <!-- Правая панель: Мои статы -->
    <div class="panel">
        <h3>Ваши ресурсы</h3>
        <p>Ваше HP: <span class="hp-bar">${me.hp}</span></p>
        <p>Золото: <span class="currency">${me.currency}</span></p>
        <hr style="border: 0.5px solid #333;">
        <p>В колоде: ${len(me.deck)} карт</p>
    </div>
</div>
