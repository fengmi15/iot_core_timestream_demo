import time
import random
import ssl
import paho.mqtt.client as mqtt
import json

# Configure AWS IoT credentials and region
iot_endpoint = '<IoT_endpoint>'
root_ca_path = 'AmazonRootCA1.pem'
certificate_path = 'device_certificate.pem.crt'
private_key_path = 'private.pem.key'

# Initialize MQTT client
mqtt_client = mqtt.Client('temperature_sensor', clean_session=False)

# Configure TLS/SSL certificates
mqtt_client.tls_set(ca_certs=root_ca_path,
                    certfile=certificate_path,
                    keyfile=private_key_path,
                    cert_reqs=ssl.CERT_REQUIRED,
                    tls_version=ssl.PROTOCOL_TLSv1_2,
                    ciphers=None)

# Connect to AWS IoT MQTT broker
mqtt_client.connect(iot_endpoint, port=8883, keepalive=60)

# Start network loop in background
mqtt_client.loop_start()

# Publish random numbers between 30 and 50
message_count = 0
while message_count < 10:
    random_number = random.randint(30, 50)
    mqtt_client.publish('clab-topic', payload=json.dumps({'temperature':random_number}), qos=1)
    print('temperature: ' + str(random_number))
    message_count += 1
    time.sleep(1)

# Disconnect from the MQTT broker
mqtt_client.loop_stop()
mqtt_client.disconnect()
