# python_simulation/sensor_simulator.py

import random


def generate_sensor_data():

    sensor_data = {

        "temperature":
            random.randint(20, 45),

        "humidity":
            random.randint(30, 90),

        "soil_moisture":
            random.randint(10, 100),

        "light_intensity":
            random.randint(100, 1000),

        "water_level":
            random.randint(10, 100)

    }

    return sensor_data