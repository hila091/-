from net_bug import airport_utils
from net_bug.people.abstracts.employee import Employee
from net_bug.things.enums.flight_status import FlightStatus

#טייססססססס
class Pilot(Employee):
    def __init__(self, id: int, first_name: str, last_name: str, age: int, phone_num: str, employee_num: int,
                 is_on_shift: bool, airplane_type: str, flight_id:int =None):
        super().__init__(id, first_name, last_name, age, phone_num, employee_num, is_on_shift)
        self._airplane_type = airplane_type
        self._flight_id = flight_id

    @property
    def airplane_type(self):
        return self._airplane_type

    @airplane_type.setter
    def airplane_type(self, value):
        self._airplane_type = value

    @property
    def flight_id(self):
        return self._flight_id if self._flight_id is not None else "not assigned to a flight currently"

    @flight_id.setter
    def flight_id(self, value):
        self._flight_id = value

    # הפיכה של האובייקט למילון כדי שיכנס לקובץ יפה יפה

    def to_dict(self):
        data = super().to_dict()  # get base class dict
        data.update({
            "type": "Pilot",
            "airplane_type": self.airplane_type,
            "flight_id": self.flight_id if self._flight_id else None
        })
        return data

    # מתודה סטטית של הפיכה חזרה ממילון לאובייקט כדי שיקרא מהקובץ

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
            airplane_type=data["airplane_type"],
            flight_id=data["flight_id"]
        )
    def _str_(self):
        return (super().__str__() +
                f", Plane Type: {self.airplane_type},  Flight ID: {self.flight_id}")

#הכרזת תחילת טיסה
    def announcement_start_flight(self):
        print(f"{self._first_name} {self._last_name} : Ladies and gentlemen, we are ready for takeoff!")

#הכרזת סוף טיסה
    def announcement_end_flight(self):
        print(f"{self._first_name} {self._last_name} : We have landed safely. Thank you for flying with us!")

# הכרזת מקרה חירום
    def announcement_emergency(self):
        print(f"{self._first_name} {self._last_name} : Attention! We are experiencing an emergency. Please remain calm.")

#המראה של טיסה שכוללת שינוי סטטוס והכרזה
    def start_flight(self):
        from net_bug.airport_utils import AIRPORT

        for f in AIRPORT.all_flights :
            if f.flight_id ==self.flight_id:
                f.Flight_status = FlightStatus.DEPARTED
        print(f"Flight {self.flight_id} has taken off.")
        print(f"Status update to 'DEPARTED'.")
        self.announcement_start_flight()

#נחיתה שכוללת  שינוי סטטוס והכרזה מתאימה כמובן
    def end_flight(self):

        for f in airport_utils.AIRPORT.all_flights:
            if f.flight_id == self.flight_id:
                f.Flight_status = FlightStatus.ARRIVED

        print(f"Flight {self.flight_id} has landed.")
        print(f"Status updated to 'ARRIVED'.")
        self.flight_id=None
        self.announcement_end_flight()


#הדפסת נתונים של מטוס
    def show_plane_details(self):
        for f in airport_utils.AIRPORT.all_flights:
            if f.flight_id == self.flight_id:
                print(f.plane)

#הדפסת נתונים של הטיסה
    def show_flight_details(self):

        flight= next((f for f in airport_utils.AIRPORT.all_flights if f.flight_id==self.flight_id))
        print(flight)