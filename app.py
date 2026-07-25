from flask import Flask, render_template, jsonify, request
import random

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/generate", methods=["POST"])
def generate_problem():
    data = request.get_json()
    operation = data.get("operation", "suma")
    difficulty = data.get("difficulty", 1)

    if difficulty == 1:
        a, b = random.randint(1, 10), random.randint(1, 10)
    elif difficulty == 2:
        a, b = random.randint(10, 50), random.randint(10, 50)
    else:
        a, b = random.randint(50, 200), random.randint(50, 200)

    if operation == "suma":
        answer = a + b
        symbol = "+"
    elif operation == "resta":
        if a < b:
            a, b = b, a
        answer = a - b
        symbol = "-"
    elif operation == "multiplicacion":
        if difficulty == 1:
            a, b = random.randint(1, 10), random.randint(1, 10)
        elif difficulty == 2:
            a, b = random.randint(2, 12), random.randint(2, 12)
        else:
            a, b = random.randint(5, 15), random.randint(5, 15)
        answer = a * b
        symbol = "x"
    elif operation == "division":
        b = random.randint(1, 12) if difficulty <= 2 else random.randint(2, 15)
        answer = random.randint(1, 12) if difficulty <= 2 else random.randint(2, 15)
        a = b * answer
        symbol = "/"
    else:
        return jsonify({"error": "Operación no válida"}), 400

    return jsonify({
        "a": a,
        "b": b,
        "operation": operation,
        "symbol": symbol,
        "answer": answer,
        "difficulty": difficulty
    })

@app.route("/api/check", methods=["POST"])
def check_answer():
    data = request.get_json()
    user_answer = data.get("user_answer")
    correct_answer = data.get("correct_answer")

    try:
        is_correct = int(user_answer) == int(correct_answer)
    except (ValueError, TypeError):
        is_correct = False

    return jsonify({"correct": is_correct, "correct_answer": correct_answer})

if __name__ == "__main__":
    app.run(debug=True, port=5000)
