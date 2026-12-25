from employee import Employee

class Manager(Employee):
    def __init__(self,name,salary,bonus):
        super().__init__(name,salary)
        self.bonus=bonus

    def get_pay(self):
        return super().get_pay()+self.bonus
    