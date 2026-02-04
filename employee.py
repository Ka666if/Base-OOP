class Employee:
    def __init__(self, name: str, salary: float):
        self.name = name
        self._salary = salary  

    def calculate_pay(self) -> float:
        return self._salary

    def get_details(self) -> str:
        return f"Сотрудник: {self.name}, должность: Employee"


class Manager(Employee):
    def __init__(self, name: str, salary: float, bonus: float):
        super().__init__(name, salary)
        self.bonus = bonus

    def calculate_pay(self) -> float:
        return self._salary + self.bonus


class Developer(Employee):
    def __init__(self, name: str, salary: float, language: str):
        super().__init__(name, salary)
        self.language = language

    def get_details(self) -> str:
        return f"Разработчик: {self.name}, язык: {self.language}"


employees = [
    Employee("Иван", 50000),
    Manager("Анна", 70000, 15000),
    Developer("Сергей", 80000, "Python")
]

for emp in employees:
    print(emp.get_details())
    print(f"Итоговая зарплата: {emp.calculate_pay()}\n")


