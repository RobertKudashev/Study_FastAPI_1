
from typing import Optional
from dataclasses import dataclass, field

from .schemas import EmployeeCreate, Employee


@dataclass
class EmployeeStorage:
    last_id: int = 0
    employees: dict[int, Employee] = field(default_factory=dict)

    @property
    def next_id(self):
        self.last_id += 1
        return self.last_id

    def create_employee(self, employee_create: EmployeeCreate):
        new_id = self.next_id
        employee = Employee(id=new_id, **employee_create.model_dump())
        self.employees[new_id] = employee
        return employee

    def list_employees(self):
        return list(self.employees.values())

    def get_employee_by_id(self, employee_id: int) -> Optional[Employee]:
        return self.employees.get(employee_id)

    def delete_employee_by_id(self, employee_id: int) -> None:
        self.employees.pop(employee_id, None)


storage = EmployeeStorage()
