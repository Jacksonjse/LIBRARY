from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/books")
def books():
    return jsonify({"module": "Books", "status": "Available books list"})

@app.route("/members")
def members():
    return jsonify({"module": "Members", "status": "Registered members list"})

@app.route("/issues")
def issues():
    return jsonify({"module": "Issues", "status": "Books issued to members"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
