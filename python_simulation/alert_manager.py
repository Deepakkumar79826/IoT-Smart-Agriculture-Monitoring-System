# python_simulation/alert_manager.py

from datetime import datetime

from config.settings import (
    HIGH_TEMPERATURE_THRESHOLD,
    LOW_WATER_LEVEL_THRESHOLD,
    SOIL_MOISTURE_THRESHOLD,
    ALERT_FILE
)


def generate_alerts(
        soil_moisture,
        temperature,
        water_level
):
    alerts = []

    if soil_moisture < SOIL_MOISTURE_THRESHOLD:
        alerts.append(
            "LOW SOIL MOISTURE - Irrigation Required"
        )

    if temperature > HIGH_TEMPERATURE_THRESHOLD:
        alerts.append(
            "HIGH TEMPERATURE DETECTED"
        )

    if water_level < LOW_WATER_LEVEL_THRESHOLD:
        alerts.append(
            "LOW WATER TANK LEVEL"
        )

    save_alerts(alerts)

    return alerts


def save_alerts(alerts):

    if not alerts:
        return

    with open(ALERT_FILE, "a") as file:

        for alert in alerts:

            file.write(
                f"[{datetime.now()}] {alert}\n"
            )