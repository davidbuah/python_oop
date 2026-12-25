from employee import Employee

class Developer(Employee):
    def __init__(self,name,salary,language):
        super().__init__(name,salary)
        self.language=language

    def describe(self):
        return super().describe()+(f" and writes {self.language}")