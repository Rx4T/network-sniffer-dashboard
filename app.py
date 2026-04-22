from flask import Flask, render_template, jsonify, request
import threading
from sniffer import start_sniffing, packets_data

app = Flask(__name__)

thread = threading.Thread(target=start_sniffing)
thread.daemon = True
thread.start()

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/data")
def data():
    protocol_filter = request.args.get("protocol")

    if protocol_filter:
        filtered = [p for p in packets_data if p["protocol"] == protocol_filter.upper()]
        return jsonify(filtered[-30:])
    
    return jsonify(packets_data[-30:])

if __name__ == "__main__":
    app.run(debug=True)