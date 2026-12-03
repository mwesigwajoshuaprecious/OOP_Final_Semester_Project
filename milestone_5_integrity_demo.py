"""Milestone 5: a small end-to-end example using the earlier milestone classes."""

from milestone_2_encapsulation import (
    Household,
    Invoice,
    Payment,
    Pickup,
    Schedule,
    Zone,
)
from milestone_3_inheritance import Collector, Driver
from milestone_4_polymorphism import show_team_duties


def main():
    # Create one service zone and a household registered in that zone.
    zone = Zone("Z01", "Ntinda")
    household = Household(
        "H001", "ACC-001", "Sample Household", "Ntinda, Kampala", zone, 25000
    )

    # Make a monthly invoice. The amount defaults to the household's monthly fee.
    invoice = Invoice("INV-001", "November 2026", household)
    print("Invoice balance:", invoice.balance, "UGX")

    # Record a partial payment. The invoice itself tracks the new balance.
    payment = Payment("PAY-001", "RCP-001", invoice, 10000)
    print("Receipt:", payment.receipt_no)
    print("Invoice status:", invoice.status)
    print("Balance still due:", invoice.balance, "UGX")

    # Assign staff and create a date-specific route schedule for the zone.
    collector = Collector("S01", "Amina")
    schedule = Schedule("SCH-001", zone, collector, "30/11/2026")
    pickup = household.request_pickup("PU-001")
    schedule.add_pickup(pickup)
    print("Pickup status:", pickup.status)

    # A collector completes the scheduled pickup.
    pickup.change_status("Collected")
    print("Pickup status after collection:", pickup.status)

    # Polymorphism: different staff objects share the perform_duty interface.
    team = [collector, Driver("S02", "Peter")]
    show_team_duties(team)


if __name__ == "__main__":
    main()
