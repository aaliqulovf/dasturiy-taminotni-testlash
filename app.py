from flask import Flask, render_template, request, redirect, session, jsonify
from komissiya import komissiya

app = Flask(__name__)
app.secret_key = "oquv-kalit"


@app.route("/", methods=["GET", "POST"])
def kirish():
    xato = None
    if request.method == "POST":
        telefon = request.form["telefon"]
        parol = request.form["parol"]
        if telefon == "901234567" and parol == "Hamyon2026":
            session["balans"] = 500_000
            return redirect("/hamyon")
        xato = "Telefon yoki parol noto‘g‘ri"
    return render_template("kirish.html", xato=xato)


@app.route("/hamyon")
def hamyon():
    if "balans" not in session:
        return redirect("/")
    return render_template("hamyon.html", balans=session["balans"])


def summani_ol(malumot):
    summa = malumot.get("summa")
    if isinstance(summa, str) and summa.isdigit():
        summa = int(summa)
    if type(summa) is not int or summa <= 0:
        return None
    return summa


@app.post("/api/kirish")
def api_kirish():
    d = request.json
    if d.get("telefon") == "901234567" and d.get("parol") == "Hamyon2026":
        session["balans"] = 500_000
        return jsonify(xabar="Xush kelibsiz")
    return jsonify(xato="Telefon yoki parol noto‘g‘ri"), 401


@app.get("/api/balans")
def api_balans():
    if "balans" not in session:
        return jsonify(xato="Avval tizimga kiring"), 401
    return jsonify(balans=session["balans"])


@app.post("/api/otkazma")
def otkazma():
    if "balans" not in session:
        return jsonify(xato="Avval tizimga kiring"), 401
    summa = summani_ol(request.json)
    if summa is None:
        return jsonify(
            xato="Summa musbat butun son bo‘lishi kerak"), 400
    jami = summa + komissiya(summa)
    if jami > session["balans"]:
        return jsonify(xato="Mablag‘ yetarli emas"), 400
    session["balans"] -= jami
    return jsonify(balans=session["balans"])


if __name__ == "__main__":
    app.run(port=5000)
