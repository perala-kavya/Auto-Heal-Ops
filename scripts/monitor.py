import time
import subprocess
import requests

CONTAINER_NAME = "project_phoenix_app"
URL = "http://localhost:5000/health"

while True:
    try:
        response = requests.get(URL, timeout=5)
        if response.status_code != 200:
            raise Exception("Unhealthy")
    except:
        print("App unhealthy. Restarting container...")
        subprocess.run(["docker", "restart", CONTAINER_NAME])

    time.sleep(30)