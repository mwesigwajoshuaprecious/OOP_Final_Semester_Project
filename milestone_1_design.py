class Zone:
    """A collection area. Has many households and many schedules."""

    def __init__(self, zone_id, zone_name):
        self.zone_id = zone_id
        self.zone_name = zone_name
        self.households = []   
        self.schedules = []    

    def add_household(self, household):
        if household not in self.households:
            self.households.append(household)

    def __str__(self):
        return self.zone_name


class Household:
    """A customer household. Belongs to one zone, has invoices and pickups."""

    def __init__(self, household_id, account_no, monthly_fee, zone):
        self.household_id = household_id
        self.account_no = account_no
        self.monthly_fee = monthly_fee
        self.zone = zone        
        self.invoices = []      
        self.pickups = []       
        zone.add_household(self)

    def request_pickup(self, pickup_id):
        """Create a new Pickup for this household."""
        pickup = Pickup(pickup_id, self)
        self.pickups.append(pickup)
        return pickup


class Invoice:
    """A monthly bill for one household. Can have many payments."""

    def __init__(self, invoice_id, month, amount, household):
        self.invoice_id = invoice_id
        self.month = month
        self.amount = amount
        self.household = household  
        self.payments = []          
        household.invoices.append(self)

    def record_payment(self, payment_id, receipt_no, amount):
        """Create a Payment for this invoice and keep it in the list."""
        payment = Payment(payment_id, receipt_no, amount, self)
        self.payments.append(payment)
        return payment


class Payment:
    """Money paid towards one invoice."""

    def __init__(self, payment_id, receipt_no, amount, invoice):
        self.payment_id = payment_id
        self.receipt_no = receipt_no
        self.amount = amount
        self.invoice = invoice      


class Staff:
    """Base class for all staff members."""

    def __init__(self, staff_id, name, role_name):
        self.staff_id = staff_id
        self.name = name
        self.role_name = role_name
        self.schedules = []         

    def perform_duty(self):
        return "Staff member supports rubbish collection operations."


class Collector(Staff):
    """Inheritance: Collector is a Staff."""

    def __init__(self, staff_id, name):
        super().__init__(staff_id, name, "Collector")

    def perform_duty(self):
        return "Collects household rubbish and updates pickup status."


class Driver(Staff):
    """Inheritance: Driver is a Staff."""

    def __init__(self, staff_id, name):
        super().__init__(staff_id, name, "Driver")

    def perform_duty(self):
        return "Drives the collection vehicle along the assigned route."


class Schedule:
    """A collection day for one zone, assigned to one staff member."""

    def __init__(self, schedule_id, date, zone, staff):
        self.schedule_id = schedule_id
        self.date = date
        self.zone = zone            
        self.staff = staff          
        self.pickups = []           
        zone.schedules.append(self)
        staff.schedules.append(self)

    def add_pickup(self, pickup):
        """Add a pickup to this schedule."""
        if pickup not in self.pickups:
            self.pickups.append(pickup)
        if pickup.schedule is not self:
            pickup.assign_schedule(self)


class Pickup:
    """A request to collect rubbish from one household."""

    STATUSES = ("Requested", "Scheduled", "Collected", "Cancelled")

    def __init__(self, pickup_id, household):
        self.pickup_id = pickup_id
        self.household = household  
        self.schedule = None        
        self.status = "Requested"

    def assign_schedule(self, schedule):
        """Link this pickup to a schedule and mark it Scheduled."""
        self.schedule = schedule
        self.status = "Scheduled"
        if self not in schedule.pickups:
            schedule.pickups.append(self)

    def change_status(self, new_status):
        """Change the status (Requested -> Scheduled -> Collected / Cancelled)."""
        if new_status not in self.STATUSES:
            raise ValueError("Unknown pickup status: " + str(new_status))
        self.status = new_status


if __name__ == "__main__":
    
    zone = Zone("Z01", "Kawempe")
    home = Household("H01", "ACC-1001", 20000, zone)

    invoice = Invoice("INV-01", "January", home.monthly_fee, home)
    payment = invoice.record_payment("PAY-01", "RCT-001", 20000)

    collector = Collector("S01", "Amina")
    driver = Driver("S02", "Peter")
    schedule = Schedule("SCH-01", "2026-12-01", zone, collector)

    pickup = home.request_pickup("P01")
    print("Pickup status:", pickup.status)          
    schedule.add_pickup(pickup)
    print("Pickup status:", pickup.status)          
    pickup.change_status("Collected")
    print("Pickup status:", pickup.status)          

    print("Households in", zone, ":", len(zone.households))
    print("Invoices for H01:", len(home.invoices))
    print("Payments on INV-01:", len(invoice.payments))
    print("Pickups in SCH-01:", len(schedule.pickups))
    print("Schedules for", collector.name, ":", len(collector.schedules))

    
    for person in (collector, driver):
        print(person.name, "-", person.perform_duty())
