import network, time, dht, machine
from umqtt.simple import MQTTClient
import ujson

# --- Configuration ---
WIFI_SSID     = "Hassan's S21+"
WIFI_PASSWORD = "123456789"
MQTT_BROKER   = "192.168.100.8"   
MQTT_TOPIC    = b"iot/lab/sensor"
DEVICE_ID     = "esp32-lab-01"

# --- Connect to WiFi ---
def connect_wifi():
    wlan = network.WLAN(network.STA_IF)
    wlan.active(True)
    wlan.connect(WIFI_SSID, WIFI_PASSWORD)
    print("Connecting to WiFi", end="")
    while not wlan.isconnected():
        print(".", end="")
        time.sleep(0.5)
    print("\nConnected! IP:", wlan.ifconfig()[0])

# --- Main Loop ---
sensor = dht.DHT22(machine.Pin(4))
connect_wifi()

client = MQTTClient(DEVICE_ID, MQTT_BROKER)
client.connect()
print("MQTT connected.")

while True:
    try:
        sensor.measure()
        payload = ujson.dumps({
            "device": DEVICE_ID,
            "temperature": sensor.temperature(),
            "humidity": sensor.humidity()
        })
        client.publish(MQTT_TOPIC, payload)
        print("Published:", payload)
    except Exception as e:
        print("Error:", e)
    time.sleep(5)