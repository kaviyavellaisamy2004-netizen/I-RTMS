`import subprocess
import time
import sys
import os
print(" Starting Flask server...")
# Get absolute path of current folder
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
# Start app.py with full path
flask_process = subprocess.Popen([
    sys.executable,
    os.path.join(BASE_DIR, "app.py")
])
time.sleep(3)
print(" Starting Bus Sender...")
# Start bus_sender.py with full path
bus_process = subprocess.Popen([
    sys.executable,
    os.path.join(BASE_DIR, "bus_sender.py")
])
print(" Both services started successfully!")
try:
    # Keep main.py running
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    print("\n Stopping everything...")
    flask_process.terminate()
    bus_process.terminate()
    print("All processes stopped.")