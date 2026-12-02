"""Milestone 5: a small end-to-end example using the earlier milestone classes."""

from Milestone_2_Encapsulation import (
    Household,
    Invoice,
    Payment,
    Pickup,
    Schedule,
    Zone,
)
from Milestone_3_Inheritance import Collector, Driver
from Milestone_4_Polymorphism import show_team_duties


def main():
    zone = Zone("Z01", "Ntinda")
    household = Household(
        "H001", "ACC-001", "Sample Household", "Ntinda, Kampala", zone, 25000
    )

    
    invoice = Invoice("INV-001", "November 2026", household)
    print("Invoice balance:", invoice.balance, "UGX")

    
    payment = Payment("PAY-001", "RCP-001", invoice, 10000)
    print("Receipt:", payment.receipt_no)
    print("Invoice status:", invoice.status)
    print("Balance still due:", invoice.balance, "UGX")


    collector = Collector("S01", "Amina")
    schedule = Schedule("SCH-001", zone, collector, "30/11/2026")
    pickup = household.request_pickup("PU-001")
    schedule.add_pickup(pickup)
    print("Pickup status:", pickup.status)


    pickup.change_status("Collected")
    print("Pickup status after collection:", pickup.status)


    team = [collector, Driver("S02", "Peter")]
    show_team_duties(team)


if __name__ == "__main__":
    main()
