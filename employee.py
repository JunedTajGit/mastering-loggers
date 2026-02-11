import logging

logging.basicConfig(
    filename="employee.log",
    level=logging.INFO,
    format="%(levelname)s:%(name)s:%(message)s",
)


class Employee:
    """A sample employee class"""

    def __init__(self, first, last):
        self.first = first
        self.last = last

        logging.info(f"Created Employee: {self.fullname} {self.email}")

    @property
    def email(self):
        return f"email: {self.first}{self.last}@email.com"

    @property
    def fullname(self):
        return f"{self.first}{self.last}"


emp1 = Employee("Jhon", "Marchant")
emp2 = Employee("Robin", "Paul")
