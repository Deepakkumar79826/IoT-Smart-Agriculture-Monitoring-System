# 🌱 IoT-Enabled Smart Agriculture Monitoring System

## 📌 Project Overview

The **IoT-Enabled Smart Agriculture Monitoring System** is a Python-based smart farming solution designed to monitor environmental and soil conditions in real time. The system simulates IoT sensors, analyzes agricultural data, generates alerts, controls irrigation decisions, logs sensor readings, and visualizes information through an interactive dashboard.

This project demonstrates core IoT concepts such as sensor monitoring, data processing, automation, alert generation, data logging, and dashboard visualization without requiring physical hardware.

---

## 🚀 Features

### 🌡 Environmental Monitoring

* Temperature Monitoring
* Humidity Monitoring
* Light Intensity Monitoring

### 🌱 Soil Monitoring

* Soil Moisture Detection
* Irrigation Requirement Analysis

### 💧 Water Management

* Water Tank Level Monitoring
* Pump ON/OFF Decision Logic

### 🚨 Smart Alerts

* Low Soil Moisture Alert
* High Temperature Alert
* Low Water Level Alert

### 📊 Data Analytics

* CSV Data Logging
* Historical Data Tracking
* Interactive Dashboard Visualization

### ☁ IoT Simulation

* Virtual Sensor Data Generation
* Real-Time Monitoring
* Smart Agriculture Workflow

---

## 🎯 Problem Statement

Traditional farming often relies on manual field inspection, which can lead to:

* Water wastage
* Over-irrigation
* Under-irrigation
* Delayed response to environmental changes
* Reduced crop productivity

This system provides an intelligent monitoring solution that helps farmers make informed irrigation decisions based on real-time sensor data.

---

## 🏗 System Architecture

```text
Virtual Sensors
      │
      ▼
Sensor Data Generation
      │
      ▼
Data Processing Engine
      │
      ├── Threshold Checking
      ├── Alert Generation
      ├── Pump Decision Logic
      └── Data Logging
      │
      ▼
CSV Database
      │
      ▼
Streamlit Dashboard
      │
      ▼
Real-Time Monitoring & Alerts
```

---

## ⚙️ Technology Stack

### Programming Language

* Python 3.x

### Libraries

* Streamlit
* Pandas
* NumPy
* Plotly

### Concepts Used

* Internet of Things (IoT)
* Sensor Simulation
* Automation
* Data Logging
* Dashboard Development
* Smart Agriculture
* Data Analytics

---

## 📂 Project Structure

```text
IoT-Smart-Agriculture-Monitoring-System/
│
├── dashboard/
│   └── app.py
│
├── python_simulation/
│   ├── sensor_simulator.py
│   ├── irrigation_controller.py
│   ├── alert_manager.py
│   └── data_logger.py
│
├── config/
│   └── settings.py
│
├── data/
│   └── agriculture_data.csv
│
├── outputs/
│   └── alerts.log
│
├── requirements.txt
├── .gitignore
├── main.py
└── README.md
```

---

## 🔧 Installation

### 1. Clone Repository

```bash
git clone https://github.com/yourusername/IoT-Smart-Agriculture-Monitoring-System.git
```

### 2. Navigate to Project

```bash
cd IoT-Smart-Agriculture-Monitoring-System
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶ Running the Project

### Start Agriculture Monitoring System

```bash
python main.py
```

### Launch Dashboard

```bash
streamlit run dashboard/app.py
```

---

## 📈 Dashboard Features

The Streamlit dashboard displays:

* Real-Time Temperature
* Real-Time Humidity
* Soil Moisture Status
* Water Level Status
* Sensor Trend Graphs
* Historical Records

---

## 🚨 Alert Conditions

| Condition           | Alert                  |
| ------------------- | ---------------------- |
| Soil Moisture < 40% | Irrigation Required    |
| Temperature > 38°C  | High Temperature Alert |
| Water Level < 20%   | Low Water Tank Alert   |

---

## 💡 Pump Automation Logic

```python
if soil_moisture < 40:
    pump = "ON"
else:
    pump = "OFF"
```

The pump is automatically activated when soil moisture falls below the defined threshold.

---

## 📊 Sample Output

```text
Temperature : 34 °C
Humidity    : 72 %
Soil Moist. : 28 %
Light       : 645 Lux
Water Level : 56 %

Pump Status : ON

ALERTS
-> LOW SOIL MOISTURE - Irrigation Required
```

---

## 📷 Screenshots

Add the following screenshots inside the `images/` folder:

### Project Setup

* Folder Structure

### Monitoring System

* Console Output
* Sensor Readings

### Dashboard

* Real-Time Dashboard
* Temperature Trend
* Soil Moisture Trend

### Alerts

* Low Moisture Alert
* High Temperature Alert
* Low Water Level Alert

### GitHub

* Repository Overview

---

## 🎓 Learning Outcomes

Through this project, you will learn:

* IoT System Design
* Sensor Data Processing
* Smart Irrigation Logic
* Data Logging Techniques
* Dashboard Development
* Streamlit Visualization
* Python Automation
* GitHub Project Management
* Real-Time Monitoring Systems

---

## 🔮 Future Enhancements

* MQTT Integration
* ESP32 Hardware Integration
* ThingSpeak Cloud Dashboard
* Mobile Application
* AI-Based Irrigation Prediction
* Weather API Integration
* SMS/Email Alerts
* Machine Learning Analytics

---

## 💼 Career Relevance

This project is highly relevant for:

* IoT Engineer
* Embedded Systems Engineer
* Smart Agriculture Engineer
* Data Analyst
* Automation Engineer
* Python Developer
* Electronics Engineer
* Agritech Developer

---

## 🤝 Contributing

Contributions, suggestions, and improvements are welcome.

Feel free to fork the repository and submit pull requests.

---

## 📜 License

This project is licensed under the MIT License.

---

## 👨‍💻 Author

**Deepak Kumar**

B.Tech Student | IoT & AI Enthusiast | Python Developer | Future Agentic AI Engineer

*"Special thanks to Umesh Sir for continuous guidance and motivation throughout the learning journey."* 🚀
