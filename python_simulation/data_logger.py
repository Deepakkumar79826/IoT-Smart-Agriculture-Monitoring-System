# python_simulation/data_logger.py

import csv
import os

from config.settings import CSV_FILE


HEADER = [
    "timestamp",
    "temperature",
    "humidity",
    "soil_moisture",
    "light_intensity",
    "water_level",
    "pump_status"
]


def initialize_csv():

    if not os.path.exists(CSV_FILE):

        with open(
                CSV_FILE,
                "w",
                newline=""
        ) as file:

            writer = csv.writer(file)

            writer.writerow(HEADER)


def log_data(data):

    with open(
            CSV_FILE,
            "a",
            newline=""
    ) as file:

        writer = csv.writer(file)

        writer.writerow(data)