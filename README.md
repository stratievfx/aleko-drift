# Алеко Дрифт

Low-poly дрифт игра в браузъра: нагоре по истинския снежен паваж от Драгалевци до хижа Алеко. За телефон (изправен екран) и компютър.

**Играй:** https://stratievfx.github.io/aleko-drift/

## Управление

- **Телефон:** плъзгач за волана вляво, газ, спирачка и ръчна вдясно
- **Клавиатура:** WASD или стрелките, интервал за ръчна, C за камера, R за връщане на пътя, P за пауза

На iPhone: Сподели → „Към начален екран“, за да се отваря на цял екран.

## Промени по играта

Кодът е в `src/game.html`. След промяна пусни `python3 src/build.py`, което прави `index.html`.
За локална проба: `python3 -m http.server` и отвори http://localhost:8000.

## Класация

Резултатите се пазят във Firebase (Firestore), без сървър. Включва се така:

1. Нов проект в https://console.firebase.google.com
2. Authentication → Sign-in method → включи **Anonymous**
3. Firestore Database → Create database → регион в Европа, production mode
4. Firestore → Rules → постави съдържанието на `firebase/firestore.rules` и Publish
5. В `src/game.html` замени `/*FB*/null` с `{apiKey:'…',projectId:'…'}` и пусни `python3 src/build.py`

Докато стъпка 5 не е направена, класацията е скрита, а „Бий ме“ работи.

## Данни и библиотеки

Път: © OpenStreetMap contributors (ODbL). Височини: EU-DEM, Copernicus. three.js (MIT). Шрифтове Rubik и Russo One (OFL). Виж `LICENSES.txt`.

Това е пародия и не е свързана с производителите на колите в нея.
