from employee import Employee
from developer import Developer
from manager import Manager
staff = [
    Employee("Esi", 3000),
    Manager("Yaw", 5000, 1000),
    Developer("Abena", 4000, "Python"),
]

for person in staff:
    print(person.describe())