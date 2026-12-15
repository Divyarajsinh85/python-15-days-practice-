# date is 10/12/26
# Truck Driver Performance Management System (CLI)

import csv                  # to write cell
import json                 # to formet the data
from pathlib import Path    # to add folder and file in a path.

from models import Driver
from seed_driver_data import driver_sample_data


def driver_data(output_dir: Path = Path("data")) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    raw_drivers = driver_sample_data()

    # Convert raw dicts into validated Driver objects
    driver_objects = [Driver.from_dict(row) for row in raw_drivers]

    # Convert Driver objects back to dicts (including calculated scores & ratings)
    records = [driver.to_dict() for driver in driver_objects]

    json_path = output_dir / "BHUMI.json"
    with json_path.open("w", encoding="utf-8") as json_file:
        json.dump(records, json_file, indent=2)

    csv_path = output_dir / "BHUMI.csv"
    fieldnames = list(records[0].keys())
    with csv_path.open("w", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(records)

    print(f"Saved {len(driver_objects)} drivers to {json_path} and {csv_path}")


if __name__ == "__main__":
    driver_data()