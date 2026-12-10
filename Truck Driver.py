# date is 10/12/26 
#Truck Driver Performance Management System (CLI)

import csv                  # to write cell
import json                 # to formet the data
from pathlib import Path    # to add folder and file in a path.

def driver_sample_data() -> list [dict[str,object]]:

    return [
          {
            "driver_id": "DRV-1001",
            "name": "Ramesh Parmar",
            "email": "ramesh.parmar@fleetmail.in",
            "driver_type": "long_haul",
            "route_code": "RT-BHV-MUM",
            "fuel_efficiency_score": 88.5,
            "on_time_score": 92.0,
            "safety_score": 90.0,
            "attendance_pct": 96.0,
        },
        {
            "driver_id": "DRV-1002",
            "name": "Suresh Solanki",
            "email": "suresh.solanki@fleetmail.in",
            "driver_type": "local",
            "route_code": "RT-BHV-CITY",
            "fuel_efficiency_score": 81.0,
            "on_time_score": 85.5,
            "safety_score": 84.0,
            "attendance_pct": 91.5,
        },
        {
            "driver_id": "DRV-1003",
            "name": "Vikram Jadeja",
            "email": "vikram.jadeja@fleetmail.in",
            "driver_type": "long_haul",
            "route_code": "RT-AMD-DEL",
            "fuel_efficiency_score": 94.0,
            "on_time_score": 95.5,
            "safety_score": 96.0,
            "attendance_pct": 98.0,
        },
        {
            "driver_id": "DRV-1004",
            "name": "Mahesh Rathod",
            "email": "mahesh.rathod@fleetmail.in",
            "driver_type": "local",
            "route_code": "RT-SUR-VAPI",
            "fuel_efficiency_score": 68.0,
            "on_time_score": 72.0,
            "safety_score": 70.5,
            "attendance_pct": 82.0,
        },
        {
            "driver_id": "DRV-1005",
            "name": "Harish Makwana",
            "email": "harish.makwana@fleetmail.in",
            "driver_type": "long_haul",
            "route_code": "RT-RJK-PUNE",
            "fuel_efficiency_score": 86.0,
            "on_time_score": 89.0,
            "safety_score": 87.5,
            "attendance_pct": 94.0,
        },
        {
            "driver_id": "DRV-1006",
            "name": "Karan Gohil",
            "email": "karan.gohil@fleetmail.in",
            "driver_type": "local",
            "route_code": "RT-BHV-SIHOR",
            "fuel_efficiency_score": 77.5,
            "on_time_score": 80.0,
            "safety_score": 79.0,
            "attendance_pct": 88.0,
        },
        {
            "driver_id": "DRV-1007",
            "name": "Pravin Zala",
            "email": "pravin.zala@fleetmail.in",
            "driver_type": "long_haul",
            "route_code": "RT-AMD-JAI",
            "fuel_efficiency_score": 91.0,
            "on_time_score": 88.5,
            "safety_score": 92.5,
            "attendance_pct": 95.0,
        },
        {
            "driver_id": "DRV-1008",
            "name": "Nitin Chavda",
            "email": "nitin.chavda@fleetmail.in",
            "driver_type": "local",
            "route_code": "RT-BVR-GAND",
            "fuel_efficiency_score": 64.5,
            "on_time_score": 70.0,
            "safety_score": 66.0,
            "attendance_pct": 79.0,
        },
        {
            "driver_id": "DRV-1009",
            "name": "Deepak Baraiya",
            "email": "deepak.baraiya@fleetmail.in",
            "driver_type": "long_haul",
            "route_code": "RT-MUM-BLR",
            "fuel_efficiency_score": 89.5,
            "on_time_score": 91.0,
            "safety_score": 88.0,
            "attendance_pct": 93.5,
        },
        {
            "driver_id": "DRV-1010",
            "name": "Ashok Vaghela",
            "email": "ashok.vaghela@fleetmail.in",
            "driver_type": "local",
            "route_code": "RT-SUR-BRC",
            "fuel_efficiency_score": 83.0,
            "on_time_score": 84.5,
            "safety_score": 85.0,
            "attendance_pct": 90.0,
        },
    ]
def driver_data(output_dir: Path = Path("data")) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    drivers = driver_sample_data()

    json_path = output_dir / "BHUMI.json"
    with json_path.open("w", encoding="utf-8") as json_file:
        json.dump(drivers, json_file, indent=2)

    csv_path = output_dir / "BHUMI.csv"
    fieldnames = list(drivers[0].keys())
    with csv_path.open("w", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(drivers)

    print(f"Saved {len(drivers)} drivers to {json_path} and {csv_path}")


if __name__ == "__main__":
    driver_data()