from flask import Flask, render_template

app = Flask(__name__)

# ====== МЕНЯЙ ЗДЕСЬ ======
NAME = "солнышко"
FINAL_TEXT = (
    "Ты делаешь мои дни теплее и светлее. "
    "Мне просто захотелось сделать для тебя что-то особенное, "
    "чтобы ты улыбнулась. Спасибо, что ты есть 💖"
)
COMPLIMENTS = [
    ("😊", "У тебя самая тёплая улыбка"),
    ("✨", "Рядом с тобой всё становится ярче"),
    ("🧠", "Ты очень умная и интересная"),
    ("🌸", "Ты красивая, и снаружи, и внутри"),
    ("🎵", "С тобой легко и спокойно"),
    ("🦋", "Ты умеешь удивлять"),
]
# =========================


@app.route("/")
def index():
    return render_template(
        "index.html",
        name=NAME,
        final_text=FINAL_TEXT,
        compliments=COMPLIMENTS,
    )


if __name__ == "__main__":
    app.run(debug=True)
