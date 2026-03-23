from flask import Flask, render_template, request, jsonify

app = Flask(__name__)


expenses = {}

@app.route("/")
def home():
    return render_template("index.html")

# Add expense 
@app.route("/add", methods=["POST"])
def add_expense():
    data = request.json
    category = data["category"]

    try:
        amount = float(data["amount"])
    except:
        return jsonify({"error": "Invalid amount"})

    
    expenses[category] = expenses.get(category, 0) + amount

    return jsonify({"message": "Expense added"})

# Get all expenses 
@app.route("/get-data")
def get_data():
    return jsonify(expenses)

if __name__ == "__main__":
    app.run(debug=True)