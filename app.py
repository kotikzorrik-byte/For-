from flask import Flask, render_template

app = Flask(__name__)

# ====== МЕНЯЙ ЗДЕСЬ ======
NAME = "солнышко"  # как к ней обращаться (имя или ласковое слово)
FINAL_TEXT = (
    "Ты делаешь мои дни теплее и светлее. "
    "Мне просто захотелось сделать для тебя что-то особенное, "
    "чтобы ты улыбнулась. Спасибо, что ты есть 💖"
)
# =========================


@app.route("/")
def index():
    return render_template("index.html", name=NAME, final_text=FINAL_TEXT)


if __name__ == "__main__":
    app.run(debug=True)
