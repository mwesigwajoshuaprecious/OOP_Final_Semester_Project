"""Milestone 4: use different Staff subclasses through one shared method."""

from milestone_3_inheritance import Collector, Driver, Supervisor


def show_team_duties(team):
    """The function does not need to know each person's exact subclass."""
    for staff_member in team:
        print(staff_member.name + " (" + staff_member.role_name + "):")
        print("  " + staff_member.perform_duty())


if __name__ == "__main__":
    collection_team = [
        Collector("S01", "Amina"),
        Driver("S02", "Peter"),
        Supervisor("S03", "Grace"),
    ]
    show_team_duties(collection_team)
