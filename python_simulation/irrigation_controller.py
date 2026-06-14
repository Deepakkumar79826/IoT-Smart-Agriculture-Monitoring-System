# python_simulation/irrigation_controller.py

from config.settings import SOIL_MOISTURE_THRESHOLD


def decide_pump_status(soil_moisture):
    """
    Decide pump ON/OFF based on soil moisture.
    """

    if soil_moisture < SOIL_MOISTURE_THRESHOLD:
        return "ON"

    return "OFF"