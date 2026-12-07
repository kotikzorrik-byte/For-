# For You — интерактивный сайт на Python

## Что внутри
- 5 последовательных экранов;
- выбор ответа;
- анимированное сердце;
- мини-игра «поймай 5 звёзд»;
- финальное послание;
- адаптация под телефон.

## Локальный запуск (Windows PowerShell)
В папке проекта:
```powershell
pip install -r requirements.txt
python app.py
```
Открой http://127.0.0.1:5000

## Публикация на Render
1. Загрузи все файлы в публичный репозиторий GitHub, сохранив папку `templates`.
2. На https://render.com войди через GitHub → **New + → Web Service**.
3. Выбери репозиторий.
4. Build Command: `pip install -r requirements.txt`
5. Start Command: `gunicorn app:app`
6. Нажми Create Web Service. Полученную ссылку `https://...onrender.com` отправь ей.

## Изменить финальный текст
Открой `templates/index.html`, найди текст внутри `<div class="finalnote">` и замени его на свой.
