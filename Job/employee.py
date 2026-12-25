class Employee:
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary

    def get_pay(self):
        return self.salary

    def describe(self):
       return f"{self.name} earns {self.get_pay()}"

    