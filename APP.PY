from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/calculate", methods=["POST"])
def calculate():
    data = request.json

    roommates = data.get("roommates", [])
    expenses = data.get("expenses", [])

    total_expense = sum(float(e["amount"]) for e in expenses)
    split = total_expense / len(roommates) if roommates else 0

    result = []
    for r in roommates:
        paid = float(r["paid"])
        balance = round(paid - split, 2)
        result.append({
            "name": r["name"],
            "paid": paid,
            "share": round(split, 2),
            "balance": balance
        })

    return jsonify({
        "total_expense": total_expense,
        "result": result
    })

if __name__ == "__main__":
    app.run(debug=True)
