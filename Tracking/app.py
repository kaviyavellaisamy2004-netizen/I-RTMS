from flask import Flask, request, jsonify
from flask_cors import CORS
from pymongo import MongoClient
from datetime import datetime
import certifi
app = Flask(__name__)
CORS(app)
# MongoDB Connection
MONGO_URI = "mongodb+srv://shin104051_db_user:uaIrqrgzc061Jc5v@cluster1.cawpy2t.mongodb.net/bus_tracking?retryWrites=true&w=majority"
client = MongoClient(MONGO_URI, tlsCAFile=certifi.where())
db = client["iRTMS"]
collection = db["live_location"]
# -----------------------
# Update Bus Location ONLY
# -----------------------
@app.route("/update-location", methods=["POST"])
def update_location():
    data = request.json
    route_id = data.get("route_id")
    latitude = data.get("latitude")
    longitude = data.get("longitude")
    if not route_id or latitude is None or longitude is None:
        return jsonify({"error": "Invalid data"})
    #  Last location for SAME BUS மட்டும் check
    last = collection.find_one(
        {"route_id": route_id},
        sort=[("timestamp", -1)]
    )
    #  Duplicate location avoid
    if last:
        last_lat = float(last["latitude"])
        last_lon = float(last["longitude"])
        if abs(float(latitude) - last_lat) < 0.0001 and \
           abs(float(longitude) - last_lon) < 0.0001:
            print("⚠ Same location skipped")
            return jsonify({"status": "Skipped"})
    # 3 Store location
    collection.insert_one({
        "route_id": route_id,
        "latitude": latitude,
        "longitude": longitude,
        "timestamp": datetime.utcnow()
    })

    print(f"📍 {route_id} -> {latitude}, {longitude}")

    return jsonify({"status": "Stored"})
# -----------------------
# Optional: Get Latest Location (for testing)
# -----------------------
@app.route("/get-location", methods=["GET"])
def get_location():
    last = collection.find_one(sort=[("timestamp", -1)])

    if last:
        return jsonify({
            "route_id": last["route_id"],
            "latitude": last["latitude"],
            "longitude": last["longitude"]
        })

    return jsonify({
        "route_id": None,
        "latitude": None,
        "longitude": None
    })
# -----------------------
# Run Server
# -----------------------
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)