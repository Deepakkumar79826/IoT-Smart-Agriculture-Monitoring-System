# main.py

import time

from datetime import datetime

from config.settings import (
    DATA_GENERATION_INTERVAL
)

from python_simulation.sensor_simulator import (
    generate_sensor_data
)

from python_simulation.irrigation_controller import (
    decide_pump_status
)

from python_simulation.alert_manager import (
    generate_alerts
)

from python_simulation.data_logger import (
    initialize_csv,
    log_data
)


def run_system():

    initialize_csv()

    print("=" * 60)
    print("SMART AGRICULTURE MONITORING SYSTEM STARTED")
    print("=" * 60)

    while True:

        sensor = generate_sensor_data()

        pump_status = decide_pump_status(
            sensor["soil_moisture"]
        )

        alerts = generate_alerts(
            sensor["soil_moisture"],
            sensor["temperature"],
            sensor["water_level"]
        )

        row = [

            datetime.now(),

            sensor["temperature"],

            sensor["humidity"],

            sensor["soil_moisture"],

            sensor["light_intensity"],

            sensor["water_level"],

            pump_status
        ]

        log_data(row)

        print("\nSensor Readings")
        print("-" * 50)

        print(
            f"Temperature : {sensor['temperature']} °C"
        )

        print(
            f"Humidity    : {sensor['humidity']} %"
        )

        print(
            f"Soil Moist. : {sensor['soil_moisture']} %"
        )

        print(
            f"Light       : {sensor['light_intensity']} Lux"
        )

        print(
            f"Water Level : {sensor['water_level']} %"
        )

        print(
            f"Pump Status : {pump_status}"
        )

        if alerts:

            print("\nALERTS")

            for alert in alerts:
                print(f"-> {alert}")

        print("-" * 50)

        time.sleep(
            DATA_GENERATION_INTERVAL
        )


if __name__ == "__main__":
    run_system()