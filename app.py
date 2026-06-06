from flask import Flask, render_template, request, jsonify
from scanner import scan_ports

app = Flask(__name__)

# Route for the main page
@app.route("/")
def index():
    return render_template("index.html")

# Route that actually runs the scan
@app.route("/scan", methods=["POST"])
def scan():
    # Get the data sent from the browser
    data = request.get_json()
    
    host = data["host"]
    start_port = int(data["start_port"])
    end_port = int(data["end_port"])

    # Basic validation
    if start_port < 1 or end_port > 65535 or start_port > end_port:
        return jsonify({"error": "Invalid port range"}), 400

    # Run the scanner
    results = scan_ports(host, start_port, end_port)

    return jsonify({"results": results})

if __name__ == "__main__":
    app.run(debug=True)