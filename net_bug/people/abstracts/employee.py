from net_bug.people.abstracts.person import Person

#מחלקה אבסטרקטית של עובד
class Employee(Person):
    def __init__(self, id: int, first_name: str, last_name: str, age: int, phone_num: str, employee_num: int, is_on_shift: bool):
        super().__init__(id, first_name, last_name, age, phone_num)
        self._employee_num = employee_num
        self._is_on_shift = is_on_shift

#propertiesss!!!!
    @property
    def employee_num(self):
        return self._employee_num

    @employee_num.setter
    def employee_num(self, value):
        if value < 0:
            raise ValueError("Employee number cannot be negative")
        self._employee_num = value

    @property
    def is_on_shift(self):
        return self._is_on_shift

    @is_on_shift.setter
    def is_on_shift(self, value):
        self._is_on_shift = value


    def to_dict(self):
        base = super().to_dict()
        base.update({
            "employee_num": self.employee_num,
            "is_on_shift": self.is_on_shift
        })
        return base

    @classmethod
    def from_dict(cls, data):
        return cls(
            id=data["id"],
            first_name=data["first_name"],
            last_name=data["last_name"],
            age=data["age"],
            phone_num=data["phone_num"],
            employee_num=data["employee_num"],
            is_on_shift=data["is_on_shift"]
        )

#הפעולות שכל עובד יכול לעשות זה להתחיל  משמרת ולצאת ממשמרת
    def start_shift(self):
        if not self.is_on_shift:
            self._is_on_shift = True
        else:
            raise ValueError("The employee is already is shift.")

    def end_shift(self):
        if self._is_on_shift:
            self._is_on_shift = False
        else:
            raise ValueError("The employee is not on shift.")


    def __str__(self):
        return (super().__str__() +
                f", Employee Num: {self.employee_num}, On Shift: {self.is_on_shift}")
