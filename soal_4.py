import requests
import json

API_URL = "http://iot.trial.ragdalion.com:1880/iot-interview/api"

try:
    response = requests.get(API_URL)
    data = response.json()
    print("Data JSON dari API:")
    print()
except:
    print("menggunakan data simulasi:")
    data = [
        {"id":"area 1","timestamp":"2026-02-03T04:14:51.848Z","data":{"temp":27,"humidity":56}}
    ]
    print()

print("Data JSON:")
print(json.dumps(data, indent=2))
print()

sensor_id = data['id']
temp = data['data']['temp']
humidity = data['data']['humidity']
timestamp = data['timestamp']

print(f"Sensor ID: {sensor_id}")
