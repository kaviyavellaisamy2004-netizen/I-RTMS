import requests
import time
import asyncio
import json
from winsdk.windows.devices.geolocation import Geolocator, PositionAccuracy
SERVER = "http://127.0.0.1:5000/update-location"
ROUTE_ID = "R29"
async def get_location():
    locator = Geolocator()
    locator.desired_accuracy = PositionAccuracy.HIGH
    locator.desired_accuracy_in_meters = 5
    pos = await locator.get_geoposition_async()
    return (
        pos.coordinate.point.position.latitude,
        pos.coordinate.point.position.longitude
    )
while True:
    try:
        lat, lon = asyncio.run(get_location())

        data = {
            "route_id": ROUTE_ID,
            "latitude": lat,
            "longitude": lon
        }
        print(" Sending:", data)
        response = requests.post(SERVER, json=data)
        print(" Response:")
        print(json.dumps(response.json(), indent=4))
    except Exception as e:
        print(" Error:", e)
    time.sleep(5)