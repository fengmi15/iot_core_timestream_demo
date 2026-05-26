# IoT Core to Timestream Demo

End-to-end AWS IoT pipeline demonstrating MQTT device telemetry ingestion into Amazon Timestream for time-series storage and SQL-based analytics.

## Architecture

```
MQTT Client (Device Simulator)
        │
        │ MQTT Protocol (iot-topic)
        ▼
   AWS IoT Core
   ├── IoT Thing (iot-demo-device)
   ├── Certificate + Policy (TLS Authentication)
   └── IoT Rule (iot_demo_rule) ──► Amazon Timestream (iot-demo-db/iot-demo-table)
                                          │
                                          ▼
                                     SQL Query Editor
                                     (User Analytics)
```

## What This Project Demonstrates

- **IoT Device Registration**: Creating and securing an IoT Thing with X.509 certificate-based TLS authentication
- **IAM Security**: Policy-based access control for IoT Core → Timestream write permissions
- **MQTT Telemetry**: Publishing structured sensor data (temperature) to IoT Core topics
- **IoT Rules Engine**: SQL-based routing of MQTT messages to Timestream without Lambda
- **Time-Series Storage**: Ingesting and querying timestamped sensor data using Amazon Timestream

## Tech Stack

| Component | Technology |
|-----------|-----------|
| Device Simulation | Python (paho-mqtt) |
| Message Broker | AWS IoT Core |
| Authentication | X.509 Certificate + IAM Policy |
| Message Routing | AWS IoT Rules Engine |
| Database | Amazon Timestream |
| Query | SQL (Timestream Query Editor) |

## Project Structure

```
aws-iot-timestream-telemetry/
├── mqtt_publisher.py          # IoT device simulator - publishes sensor data
├── config/
│   ├── iot_policy.json        # IoT Core device policy (connect + publish)
│   └── iam_trust_policy.json  # IAM role trust policy for IoT → Timestream
├── queries/
│   └── timestream_queries.sql # Sample SQL queries for Timestream analytics
├── architecture.png           # AWS architecture diagram
└── README.md
```

## Setup & Deployment

### Prerequisites
- AWS account with IoT Core and Timestream access
- Python 3.8+
- `pip install paho-mqtt`

### Step 1: Register IoT Thing
```bash
# Via AWS Console: IoT Core → Manage → Things → Create Thing
# Thing name: iot-demo-device
```

### Step 2: Create Certificate & Policy
```bash
# Attach policy allowing iot:Connect and iot:Publish
# Download: device certificate, private key, Amazon Root CA 1
```

### Step 3: Create Timestream Database
```bash
# Database: iot-demo-db
# Table: iot-demo-table
# Memory retention: 1 hour
```

### Step 4: Create IAM Role
```bash
# Role: iot-demo-role
# Trust: iot.amazonaws.com (allows IoT Core to assume role)
# Permission: timestream:WriteRecords on iot-demo-table
```

### Step 5: Create IoT Rule
```sql
-- Rule SQL: routes all messages from iot-topic to Timestream
SELECT * FROM 'iot-topic'
-- Action: Write to Timestream (iot-demo-db/iot-demo-table)
-- Dimension: sensor=temperature
```

### Step 6: Run Device Simulator
```bash
python mqtt_publisher.py \
  --endpoint <your-iot-endpoint>.iot.<region>.amazonaws.com \
  --cert certs/device.pem.crt \
  --key certs/private.pem.key \
  --ca certs/AmazonRootCA1.pem \
  --topic iot-topic
```

### Step 7: Query Timestream
```sql
-- Verify data ingestion
SELECT * FROM "iot-demo-db"."iot-demo-table"
-- Returns timestamped temperature records (10 rows confirmed)
```

## Results

Successfully ingested real-time sensor data into Timestream:

| sensor | measure_name | time | measure_value |
|--------|-------------|------|---------------|
| temperature | temperature | 2026-05-25 18:43:35 | 35 |
| temperature | temperature | 2026-05-25 18:43:36 | 48 |
| temperature | temperature | 2026-05-25 18:43:39 | 46 |
| temperature | temperature | 2026-05-25 18:43:40 | 40 |

## Key AWS Concepts Applied

- **IoT Rules Engine** used directly for Timestream ingestion - **no Lambda required** (cost-efficient architecture)
- **Certificate-based TLS** authentication - production-grade security pattern
- **IAM least-privilege**: IoT Core only has `timestream:WriteRecords` permission
- **Time-series optimization**: Timestream's columnar storage vs general-purpose RDS for IoT workloads

## Why Amazon Timestream over S3/RDS for IoT?

| Feature | Timestream | S3 | RDS |
|---------|-----------|-----|-----|
| Time-series optimized | ✅ | ❌ | ❌ |
| SQL queries | ✅ | Limited | ✅ |
| Auto data retention | ✅ | Manual | Manual |
| IoT Core integration | Native | Via Rule | Via Lambda |
| Cost at scale | Low | Very Low | High |

## Related Work

This lab extends my professional experience architecting MQTT telemetry pipelines at scale:
- Scaled similar IoT Core pipelines to **10,000+ concurrent VINs** in production
- Benchmarked Lambda vs Step Functions vs direct IoT Rule → S3 achieving **5x cost reduction**
- Built Python stress testing framework validating **500+ concurrent MQTT connections**

## License

MIT