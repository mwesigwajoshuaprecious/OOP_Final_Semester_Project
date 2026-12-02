"""Milestone 3: meaningful Staff specializations for the collection service."""

from milestone_2_encapsulation import Staff


class Collector(Staff):
    def __init__(self, staff_id, name):
        super().__init__(staff_id, name, "Collector")

    def perform_duty(self):
        return "Collects household rubbish and updates pickup status."


class Driver(Staff):
    def __init__(self, staff_id, name):
        super().__init__(staff_id, name, "Driver")

    def perform_duty(self):
        return "Drives the collection vehicle along the assigned route."


class Supervisor(Staff):
    def __init__(self, staff_id, name):
        super().__init__(staff_id, name, "Supervisor")

    def perform_duty(self):
        return "Checks the route schedule and reviews completed pickups."


if __name__ == "__main__":
    person = Collector("S01", "Amina")
    print(person.name, "-", person.role_name)
    print(person.perform_duty())
