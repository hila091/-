from typing import List

from net_bug import airport_utils
from net_bug.people.abstracts.employee import Employee
from net_bug.people.abstracts.flight_attendant import FlightAttendant

#מחלקת דיילת אוויר

class AirAttendant(Employee,FlightAttendant):
    def __init__(self, id: int, first_name: str, last_name: str, age: int, phone_num: str,
                 employee_num: int, is_on_shift: bool
                 , is_in_flight: bool,flight_id=None):
        super().__init__(id, first_name, last_name, age, phone_num,
                         employee_num, is_on_shift)
        self._flight_id = flight_id
        self._is_in_flight = is_in_flight

#שירות לקוחות
    def customer_service(self):
        print(f"Welcome aboard flight {self.flight_id}. "
              f"Please do not stick your hands out the windows,"
              f"\nand try not to argue with each other so we can all enjoy a calm and pleasant flight. Amen.")

#בדיקת אשיורים בודק אם אפשר להכניס אותו לטיסה אם יש לו כרטיס
    def verification(self, document: int):
        # פה מה שהיא מקבלת זה את מספר הכרטיס
        print("checking ticket...")
        for f in airport_utils.AIRPORT.all_flights:
            for p in f.passengers:
                if (p.plane_ticket.ticket_num())==document:
                    print(
                        f"Hello {p.first_name} {p.last_name}, welcome aboard flight {f.flight_id} to {f.destination}. We wish you a pleasant journey!")
                    return True
            print(
                f"I'm sorry, but your flight ticket couldn't be found in our system. You will need to leave the aircraft.")
            return False

#propertiesssss!!!!!
    @property
    def flight_id(self):
        return self._flight_id

#this changedddd so send dont forget
    @flight_id.setter
    def flight_id(self, value):
        self._flight_id = value
        self._is_in_flight=True

    @property
    def is_in_flight(self):
        return self._is_in_flight

#this changedddd so send dont forget
    @is_in_flight.setter
    def is_in_flight(self, value):
        if self._flight_id and value:
            self._is_in_flight = value
        elif not self._flight_id and not value:
            self._flight_id= value

    def to_dict(self):
        base = super().to_dict()
        base.update({
            "flight": self.flight_id if self.flight_id else None,
            "is_in_flight": self.is_in_flight,
            "type": "AirAttendant"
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
            is_on_shift=data["is_on_shift"],
            flight_id=data["flight"] if data["flight"] else None,  # Make sure this method exists
            is_in_flight=data["is_in_flight"]
        )


    def __str__(self):
        flight_info = f"Flight {self.flight_id}" if self._flight_id else "No assigned flight"
        return (f" {self._first_name} {self._last_name}, "
                f"ID: {self._id}, Age: {self._age}, Phone: {self._phone_num}, "
                f"Employee #: {self._employee_num}, "
                f"On Shift: {'Yes' if self._is_on_shift else 'No'}, "
                f"In Flight: {'Yes' if self._is_in_flight else 'No'}, "
                f"{flight_info}")

