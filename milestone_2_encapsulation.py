"""Milestone 2: core classes with encapsulation and beginner-friendly validation."""


def require_text(value, field_name):
    """Reject a missing or blank text value."""
    if not isinstance(value, str) or not value.strip():
        raise ValueError(field_name + " cannot be blank")
    return value.strip()


def require_positive_number(value, field_name):
    """Reject zero, negative, or non-numeric monetary values."""
    if not isinstance(value, (int, float)) or isinstance(value, bool) or value <= 0:
        raise ValueError(field_name + " must be greater than zero")
    return value


class Zone:
    def __init__(self, zone_id, zone_name):
        self.__zone_id = require_text(str(zone_id), "Zone ID")
        self.__zone_name = require_text(zone_name, "Zone name")

    @property
    def zone_id(self):
        return self.__zone_id

    @property
    def zone_name(self):
        return self.__zone_name

    def __str__(self):
        return self.zone_name


class Household:
    def __init__(self, household_id, account_no, name, address, zone, monthly_fee):
        if not isinstance(zone, Zone):
            raise ValueError("Household must be assigned to a Zone")
        self.__household_id = require_text(str(household_id), "Household ID")
        self.__account_no = require_text(account_no, "Account number")
        self.__name = require_text(name, "Household name")
        self.__address = require_text(address, "Address")
        self.__zone = zone
        self.__monthly_fee = require_positive_number(monthly_fee, "Monthly fee")

    @property
    def household_id(self):
        return self.__household_id

    @property
    def account_no(self):
        return self.__account_no

    @property
    def name(self):
        return self.__name

    @property
    def address(self):
        return self.__address

    @property
    def zone(self):
        return self.__zone

    @property
    def monthly_fee(self):
        return self.__monthly_fee

    def request_pickup(self, pickup_id):
        return Pickup(pickup_id, self)


class Invoice:
    def __init__(self, invoice_id, month, household, amount=None):
        if not isinstance(household, Household):
            raise ValueError("Invoice must belong to a Household")
        self.__invoice_id = require_text(str(invoice_id), "Invoice ID")
        self.__month = require_text(month, "Invoice month")
        self.__household = household
        self.__amount = require_positive_number(
            household.monthly_fee if amount is None else amount, "Invoice amount"
        )
        self.__amount_paid = 0

    @property
    def invoice_id(self):
        return self.__invoice_id

    @property
    def month(self):
        return self.__month

    @property
    def household(self):
        return self.__household

    @property
    def amount(self):
        return self.__amount

    @property
    def amount_paid(self):
        return self.__amount_paid

    @property
    def balance(self):
        return self.__amount - self.__amount_paid

    @property
    def status(self):
        if self.__amount_paid == 0:
            return "Unpaid"
        if self.__amount_paid < self.__amount:
            return "Part-paid"
        return "Paid"

    def record_payment(self, amount):
        amount = require_positive_number(amount, "Payment amount")
        if amount > self.balance:
            raise ValueError("Payment cannot be greater than the invoice balance")
        self.__amount_paid += amount


class Payment:
    def __init__(self, payment_id, receipt_no, invoice, amount):
        if not isinstance(invoice, Invoice):
            raise ValueError("Payment must refer to an Invoice")
        self.__payment_id = require_text(str(payment_id), "Payment ID")
        self.__receipt_no = require_text(receipt_no, "Receipt number")
        self.__invoice = invoice
        self.__amount = require_positive_number(amount, "Payment amount")
        invoice.record_payment(self.__amount)

    @property
    def payment_id(self):
        return self.__payment_id

    @property
    def receipt_no(self):
        return self.__receipt_no

    @property
    def invoice(self):
        return self.__invoice

    @property
    def amount(self):
        return self.__amount


class Staff:
    def __init__(self, staff_id, name, role_name):
        self.__staff_id = require_text(str(staff_id), "Staff ID")
        self.__name = require_text(name, "Staff name")
        self.__role_name = require_text(role_name, "Role")

    @property
    def staff_id(self):
        return self.__staff_id

    @property
    def name(self):
        return self.__name

    @property
    def role_name(self):
        return self.__role_name

    def perform_duty(self):
        return "Staff member supports rubbish collection operations."


class Schedule:
    def __init__(self, schedule_id, zone, staff, date):
        if not isinstance(zone, Zone):
            raise ValueError("Schedule must have a Zone")
        if not isinstance(staff, Staff):
            raise ValueError("Schedule must have a Staff member")
        self.__schedule_id = require_text(str(schedule_id), "Schedule ID")
        self.__zone = zone
        self.__staff = staff
        self.__date = require_text(date, "Schedule date")
        self.__pickups = []

    @property
    def schedule_id(self):
        return self.__schedule_id

    @property
    def zone(self):
        return self.__zone

    @property
    def staff(self):
        return self.__staff

    @property
    def date(self):
        return self.__date

    @property
    def pickups(self):
        return tuple(self.__pickups)

    def add_pickup(self, pickup):
        if not isinstance(pickup, Pickup):
            raise ValueError("Only a Pickup can be added to a Schedule")
        pickup.assign_schedule(self)
        if pickup not in self.__pickups:
            self.__pickups.append(pickup)


class Pickup:
    ALLOWED_STATUS_CHANGES = {
        "Requested": ("Scheduled", "Cancelled"),
        "Scheduled": ("Collected", "Cancelled"),
        "Collected": (),
        "Cancelled": (),
    }

    def __init__(self, pickup_id, household):
        if not isinstance(household, Household):
            raise ValueError("Pickup must belong to a Household")
        self.__pickup_id = require_text(str(pickup_id), "Pickup ID")
        self.__household = household
        self.__schedule = None
        self.__status = "Requested"

    @property
    def pickup_id(self):
        return self.__pickup_id

    @property
    def household(self):
        return self.__household

    @property
    def schedule(self):
        return self.__schedule

    @property
    def status(self):
        return self.__status

    def assign_schedule(self, schedule):
        if not isinstance(schedule, Schedule):
            raise ValueError("A valid Schedule is required")
        if schedule.zone.zone_id != self.__household.zone.zone_id:
            raise ValueError("Pickup household and schedule must be in the same zone")
        if self.__schedule is not None and self.__schedule is not schedule:
            raise ValueError("Pickup is already assigned to another schedule")
        if self.__status != "Requested":
            raise ValueError("Only a Requested pickup can be scheduled")
        self.__schedule = schedule
        self.__status = "Scheduled"

    def change_status(self, new_status):
        if new_status not in self.ALLOWED_STATUS_CHANGES:
            raise ValueError("Unknown pickup status")
        allowed = self.ALLOWED_STATUS_CHANGES[self.__status]
        if new_status not in allowed:
            raise ValueError("That pickup status change is not allowed")
        if new_status == "Scheduled" and self.__schedule is None:
            raise ValueError("Assign the pickup to a schedule first")
        self.__status = new_status
