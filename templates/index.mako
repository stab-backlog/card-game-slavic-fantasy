<%inherit file="base.mako"/>

<div class="centered-container">
    <div class="login-box">
        <h1>Card Battle Online</h1>
        <form action="/join" method="post">
            <input type="text" name="username" placeholder="Ваш никнейм"
                   style="padding: 10px; margin-bottom: 10px; width: 200px;" required>
            <br>
            <button type="submit" class="btn">Играть</button>
        </form>
    </div>
</div>