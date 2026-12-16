from __future__ import annotations

from collections import Counter, defaultdict

from models import Driver, load_seed_drivers
from seed_driver_data import COMPANY_NAME


def fleet_summary(drivers: list[Driver]) -> dict[str, object]:
    # Guard clause: return zeroed metrics safely if no drivers are passed.
    if not drivers:
        return {
            "total_drivers": 0,
            "avg_behaviour_score": 0.0,
            "min_behaviour_score": 0.0,
            "max_behaviour_score": 0.0,
            "total_weight_loss_kg": 0.0,
            "total_weight_loss_rupees": 0.0,
            "total_rto_challan_rupees": 0.0,
            "total_loss_rupees": 0.0,
            "action_required_count": 0,
        }

    # Compute behavior scores and aggregate weight/RTO financial losses across the fleet.
    scores = [d.behaviour_score() for d in drivers]
    total_weight_loss_kg = round(sum(d.weight_loss_kg() for d in drivers), 2)
    total_weight_loss_rs = round(sum(d.weight_loss_rupees() for d in drivers), 2)
    total_rto_rs = round(sum(d.rto_challan_rupees for d in drivers), 2)
    total_loss_rs = round(sum(d.total_loss_rupees() for d in drivers), 2)

    return {
        "total_drivers": len(drivers),
        "avg_behaviour_score": round(sum(scores) / len(scores), 2),
        "min_behaviour_score": min(scores),
        "max_behaviour_score": max(scores),
        "total_weight_loss_kg": total_weight_loss_kg,
        "total_weight_loss_rupees": total_weight_loss_rs,
        "total_rto_challan_rupees": total_rto_rs,
        "total_loss_rupees": total_loss_rs,
        # Count drivers flagged by either low behavior score or non-zero financial loss.
        "action_required_count": sum(1 for d in drivers if d.needs_action()),
    }


def rating_breakdown(drivers: list[Driver]) -> dict[str, int]:
    # Tally how many drivers fall into each rating label.
    counts = Counter(d.behaviour_rating() for d in drivers)

    # Preserve a fixed tier order from highest to lowest, defaulting missing tiers to 0.
    ordered_tiers = [
        "Excellent",
        "Good",
        "Average",
        "Needs Attention",
        "Remove Driver",
    ]
    return {tier: counts.get(tier, 0) for tier in ordered_tiers}


def rank_drivers_by_score(drivers: list[Driver], descending: bool = True) -> list[Driver]:
    # Sort drivers by computed behavior score (highest first by default).
    return sorted(drivers, key=lambda d: d.behaviour_score(), reverse=descending)


def rank_drivers_by_loss(drivers: list[Driver], descending: bool = True) -> list[Driver]:
    # Sort drivers by total financial loss in rupees (highest loss first by default).
    return sorted(drivers, key=lambda d: d.total_loss_rupees(), reverse=descending)


def group_by_route(drivers: list[Driver]) -> dict[str, dict[str, float]]:
    # Group Driver objects into buckets keyed by normalized route_code.
    buckets: dict[str, list[Driver]] = defaultdict(list)
    for d in drivers:
        buckets[d.route_code].append(d)

    # Aggregate driver count, average score, and total financial loss per route.
    summary: dict[str, dict[str, float]] = {}
    for route, group in sorted(buckets.items()):
        avg_score = round(sum(d.behaviour_score() for d in group) / len(group), 2)
        total_loss = round(sum(d.total_loss_rupees() for d in group), 2)
        summary[route] = {
            "driver_count": len(group),
            "avg_score": avg_score,
            "total_loss_rupees": total_loss,
        }
    return summary


def print_analytics_report(drivers: list[Driver]) -> None:
    # Print each analytical section on separate, readable lines.
    summary = fleet_summary(drivers)
    ratings = rating_breakdown(drivers)
    routes = group_by_route(drivers)

    print(f"##### {COMPANY_NAME} - WEEKLY DRIVER REPORT #####\n")
    print("=== FLEET SUMMARY ===")
    for key, value in summary.items():
        print(f"  {key}: {value}")

    print("\n=== RATING BREAKDOWN ===")
    for tier, count in ratings.items():
        print(f"  {tier:<16}: {count}")

    print("\n=== BY ROUTE ===")
    for route, info in routes.items():
        print(
            f"  {route:<13} | Drivers: {info['driver_count']} | "
            f"Avg Score: {info['avg_score']:>6.2f} | Loss: Rs.{info['total_loss_rupees']:>7.2f}"
        )


# Run report only when executing this file directly, not when importing it.
if __name__ == "__main__":
    drivers = load_seed_drivers()
    print_analytics_report(drivers)