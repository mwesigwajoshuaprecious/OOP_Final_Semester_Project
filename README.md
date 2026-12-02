# OOP_Final_Semester_Project

Household Rubbish Collection System
-----------------------------------
The classes below follow the UML class diagram. Each class has its attributes
and methods, and the objects are linked to each other so the relationships
in the diagram can be seen in code.

Assumptions
-----------
1. Every household belongs to exactly one zone.
2. The household's monthly fee is the amount billed each month.
3. An invoice belongs to one household and can receive one or more payments.
4. A schedule covers one zone and is assigned to one staff member.
5. A pickup belongs to one household and has no schedule until staff assign one.
6. Pickup status: Requested -> Scheduled -> Collected.
   A Requested or Scheduled pickup may instead be Cancelled.
7. Fees and payment amounts are in UGX.

Relationship types used (and multiplicity)
------------------------------------------
INHERITANCE ("is a"):
    Collector and Driver inherit from Staff. They share staff_id, name and
    role_name, and each gives its own perform_duty().

### ASSOCIATION ("uses / knows about"): 
Two classes are linked but each one can exist as an object on its own.

   ```
    Zone       1 --- 0..* Household   (a zone has many households)
    Household  1 --- 0..* Invoice     (a household receives many invoices)
    Invoice    1 --- 0..* Payment     (an invoice can be paid in many payments)
    Zone       1 --- 0..* Schedule    (a zone has many schedules)
    Staff      1 --- 0..* Schedule    (a staff member has many schedules)
    Household  1 --- 0..* Pickup      (a household requests many pickups)
```
### AGGREGATION ("has a", whole and parts):
    Schedule 1 <>--- 0..* Pickup. A schedule keeps a list of the pickups
    it includes, but a Pickup is its own object and can exist before it is
    given a schedule.

### MULTIPLICITY:
```
"1" means exactly one;
"0..*" means zero or many.

For example, each Household belongs to exactly
 1 Zone, while a Zone can have 0..* Households.
```
