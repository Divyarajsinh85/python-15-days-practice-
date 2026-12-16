from __future__ import annotations
import re
from dataclasses import dataclass

from seed_driver_data import driver_sample_data

@dataclass
class Driver:
    driver_id: str
    name: str
    truck_number: str
    phone: str
    driver_type: str
    route_code: str
    attendance_pct: float
    fuel_efficiency_score: float = 80.0
    on_time_score: float = 80.0
    safety_score: float = 80.0
    weekly_work_hours: float = 48.0
    trips_per_week: int = 4
    rto_challan_rupees: float = 0.0
    loading_weight_kg: float = 10000.0
    unloading_weight_kg: float = 10000.0
    driver_expenses: float = 10000.0
    loss_rate_per_kg: float = 10.0

    def __post_init__(self) -> None:
        self.driver_id = str(self.driver_id).strip().upper().replace(" ", "-")
        self.name = " ".join(str(self.name).strip().split()).title()
        self.truck_number = str(self.truck_number).strip().upper().replace(" ", "-")
        self.phone = "".join(ch for ch in str(self.phone) if ch.isdigit())[-10:]
        self.driver_type = str(self.driver_type).strip().lower().replace(" ", "_")
        self.route_code = str(self.route_code).strip().upper()

        self.attendance_pct = float(self.attendance_pct)
        self.fuel_efficiency_score = float(self.fuel_efficiency_score)
        self.on_time_score = float(self.on_time_score)
        self.safety_score = float(self.safety_score)
        self.weekly_work_hours = float(self.weekly_work_hours)
        self.trips_per_week = int(self.trips_per_week)
        self.rto_challan_rupees = float(self.rto_challan_rupees)
        self.loading_weight_kg = float(self.loading_weight_kg)
        self.unloading_weight_kg = float(self.unloading_weight_kg)
        self.driver_expenses = float(self.driver_expenses)
        self.loss_rate_per_kg = float(self.loss_rate_per_kg)

        if not self.driver_id or not self.driver_id.startswith("DRV-"):
            raise ValueError(f"Invalid driver_id '{self.driver_id}': must start with 'DRV-'.")
        if len(self.name) < 2:
            raise ValueError("Driver name must be at least 2 characters.")
        if not re.fullmatch(r"[A-Z]{2}-\d{2}-[A-Z]{1,3}-\d{4}", self.truck_number):
            raise ValueError(f"Invalid truck_number '{self.truck_number}': use format GJ-04-AV-1234.")
        if not re.fullmatch(r"[6-9]\d{9}", self.phone):
            raise ValueError(f"Invalid phone '{self.phone}': must be a 10-digit Indian mobile number.")
        if not (0.0 <= self.attendance_pct <= 100.0):
            raise ValueError("attendance_pct must be between 0 and 100.")
        if self.trips_per_week < 0 or self.rto_challan_rupees < 0:
            raise ValueError("trips_per_week and rto_challan_rupees cannot be negative.")
        if self.loading_weight_kg < 0 or self.unloading_weight_kg < 0:
            raise ValueError("Loading and unloading weights cannot be negative.")

    # --- Financial & Operational Rules ---
    def weight_loss_kg(self) -> float:
        diff = self.loading_weight_kg - self.unloading_weight_kg
        return round(diff, 2) if diff > 0 else 0.0

    def weight_loss_rupees(self) -> float:
        return round(self.weight_loss_kg() * self.loss_rate_per_kg, 2)

    def total_loss_rupees(self) -> float:
        return round(self.weight_loss_rupees() + self.rto_challan_rupees, 2)

    # --- Component Scores (0 - 100) ---
    def ethics_score(self) -> float:
        loss_kg = self.weight_loss_kg()
        if loss_kg == 0:
            return round(max(0.0, min(100.0, self.safety_score)), 2)
        return round(max(0.0, 100.0 - (loss_kg * 2.0)), 2)

    def rto_compliance_score(self) -> float:
        penalty = (self.rto_challan_rupees / 500.0) * 10.0
        return round(max(0.0, min(100.0, 100.0 - penalty)), 2)

    def expense_efficiency_score(self) -> float:
        if self.trips_per_week <= 0:
            return round(max(0.0, min(100.0, self.fuel_efficiency_score)), 2)
        per_trip = self.driver_expenses / self.trips_per_week
        if per_trip <= 3000.0:
            return 100.0
        penalty = ((per_trip - 3000.0) / 1000.0) * 15.0
        return round(max(0.0, 100.0 - penalty), 2)

    def workload_score(self) -> float:
        hours_part = min(100.0, (self.weekly_work_hours / 48.0) * 100.0)
        trips_part = min(100.0, (self.trips_per_week / 4.0) * 100.0)
        return round((hours_part * 0.5) + (trips_part * 0.5), 2)

    # --- Final Score & Rating Rules ---
    def behaviour_score(self) -> float:
        score = (
            self.ethics_score() * 0.30
            + self.attendance_pct * 0.20
            + self.workload_score() * 0.20
            + self.rto_compliance_score() * 0.15
            + self.expense_efficiency_score() * 0.15
        )
        return round(max(0.0, min(100.0, score)), 2)

    def behaviour_rating(self) -> str:
        score = self.behaviour_score()
        if score >= 85:
            return "Excellent"
        if score >= 70:
            return "Good"
        if score >= 50:
            return "Average"
        if score >= 30:
            return "Needs Attention"
        return "Remove Driver"

    # --- CLI Helper Rules ---
    def needs_action(self) -> bool:
        return self.behaviour_score() < 50.0 or self.total_loss_rupees() > 0

    def cli_status_badge(self) -> str:
        rating = self.behaviour_rating()
        if rating == "Remove Driver":
            return "[REMOVE]"
        if rating == "Needs Attention":
            return "[ATTENTION]"
        return "[OK]"

    def format_cli_row(self) -> str:
        return (
            f"{self.cli_status_badge():<11} | {self.driver_id} | {self.name:<16} | {self.truck_number:<13} | "
            f"Score: {self.behaviour_score():>5.2f} | {self.behaviour_rating():<15} | "
            f"Loss: Rs.{self.total_loss_rupees():>7.2f}"
        )

    def to_dict(self) -> dict[str, object]:
        return {
            "driver_id": self.driver_id,
            "name": self.name,
            "truck_number": self.truck_number,
            "phone": self.phone,
            "driver_type": self.driver_type,
            "route_code": self.route_code,
            "attendance_pct": self.attendance_pct,
            "fuel_efficiency_score": self.fuel_efficiency_score,
            "on_time_score": self.on_time_score,
            "safety_score": self.safety_score,
            "weekly_work_hours": self.weekly_work_hours,
            "trips_per_week": self.trips_per_week,
            "rto_challan_rupees": self.rto_challan_rupees,
            "loading_weight_kg": self.loading_weight_kg,
            "unloading_weight_kg": self.unloading_weight_kg,
            "driver_expenses": self.driver_expenses,
            "weight_loss_kg": self.weight_loss_kg(),
            "weight_loss_rupees": self.weight_loss_rupees(),
            "total_loss_rupees": self.total_loss_rupees(),
            "behaviour_score": self.behaviour_score(),
            "behaviour_rating": self.behaviour_rating(),
            "needs_action": self.needs_action(),
        }

    @classmethod
    def from_dict(cls, data: dict[str, object]) -> Driver:
        return cls(
            driver_id=data.get("driver_id", ""),
            name=data.get("name", ""),
            truck_number=data.get("truck_number", ""),
            phone=data.get("phone", ""),
            driver_type=data.get("driver_type", "long_haul"),
            route_code=data.get("route_code", ""),
            attendance_pct=data.get("attendance_pct", 0.0),
            fuel_efficiency_score=data.get("fuel_efficiency_score", 80.0),
            on_time_score=data.get("on_time_score", 80.0),
            safety_score=data.get("safety_score", 80.0),
            weekly_work_hours=data.get("weekly_work_hours", 48.0),
            trips_per_week=data.get("trips_per_week", 4),
            rto_challan_rupees=data.get("rto_challan_rupees", 0.0),
            loading_weight_kg=data.get("loading_weight_kg", 10000.0),
            unloading_weight_kg=data.get("unloading_weight_kg", 10000.0),
            driver_expenses=data.get("driver_expenses", 10000.0),
            loss_rate_per_kg=data.get("loss_rate_per_kg", 10.0),
        )


def load_seed_drivers() -> list[Driver]:
    raw_drivers = driver_sample_data()
    return [Driver.from_dict(row) for row in raw_drivers]
if __name__ == "__main__":
    driver_objects = load_seed_drivers()
    for d in driver_objects:
        print(d.format_cli_row())