from datetime import datetime

from net_bug import airport_utils
from net_bug.people.abstracts.employee import Employee
from net_bug.people.air_attendant import AirAttendant
from net_bug.things.enums.destinations import Destinations
from net_bug.things.enums.flight_status import FlightStatus
from net_bug.things.enums.sections import Sections
from net_bug.things.flight import Flight
from net_bug.things.plane import Plane
from net_bug.people.ground_attendant import GroundAttendant
from net_bug.people.pilot import Pilot
from net_bug.people.security_guard import SecurityGuard

#מחלקת מנהל משמרת

class ShiftManager(Employee):
    def __init__(self, id: int, first_name: str, last_name: str, age: int, phone_number: str,
                 employee_num: int, is_on_shift: bool, section: Sections, workers_in_section: list[int] =None):
        super().__init__(id, first_name, last_name, age, phone_number, employee_num, is_on_shift)
        self._section = section
        self._workers_in_section = workers_in_section  # list of Employee ids

#שולאים לתז של עובד ואז מכניס אותו לרשימה
    def add_to_list(self):
        try:
            emp_id= int(input("Enter employee id to add to list: "))
            emp:Employee= next((e for e in airport_utils.AIRPORT.all_staff if e.id == emp_id), None)
            if not emp:
                print("This employee doesn't exist")

            elif emp in self.workers_in_section:
                print("This employee is already in this section")

            else:
                self.workers_in_section.append(emp_id)
                if isinstance(emp,SecurityGuard) or isinstance(emp,GroundAttendant):
                    emp.section=self.section

        except Exception as e:
            print(f"Error: {e}")

#בדיוק אותו הדבר רק מוריד את העובד מהרשימה
    def remove_from_list(self):
        try:
            emp_id = int(input("Enter employee id to remove from the list: "))
            emp: Employee = next((e for e in self.workers_in_section if e== emp_id), None)
            if not emp:
                print("This employee isn't on the list")
            else:
                self.workers_in_section.remove(emp_id)
                # emp.section= None

        except Exception as e:
            print(f"Error: {e}")

#יצירת טיסה
    @staticmethod
    def create_a_flight( all_flights:list[Flight]):
        while True:

            print("\n✈️  --- Create a Flight ---")
            try:
                #קבלת כל הפרמטרים לטיסה.....
                flight_id = int(input("Enter Flight ID: "))
                for f in all_flights:
                    if f.flight_id==flight_id:
                        print("this flight id already exists")
                        break

                print("\nSelect Origin:")
                origin = airport_utils.select_enum(Destinations)
                print("\nSelect Destination:")
                destination = airport_utils.select_enum(Destinations)

#בדיקה שלא אותו מקור ויעד
                if origin == destination:
                    print("Origin and destination cannot be the same.")
                    continue

                gate = input("Enter Gate: ")

                departure_str = input("Enter departure date (YYYY-MM-DD HH:MM): ")
                departure_date = datetime.strptime(departure_str, "%Y-%m-%d %H:%M")

                arrival_str = input("Enter arrival date (YYYY-MM-DD HH:MM): ")
                arrival_date = datetime.strptime(arrival_str, "%Y-%m-%d %H:%M")
#בידדקה שזמן ההדעה הוא אחרי זמן היציאה
                if arrival_date <= departure_date:
                    print("Arrival must be after departure.")
                    continue


                flight_status= FlightStatus.SCHEDULED

#בחירת מטוס אם אין מטוסים ברשימה הוא לוקח את הדיפולטיבי

                if not airport_utils.AIRPORT.all_planes  :
                    plane=Plane(123456,17,20000.5,15)
                    airport_utils.AIRPORT.all_planes.append(plane)
                else:
                    print("\nSelect Plane:")

                    plane = airport_utils.select_from_list(airport_utils.AIRPORT.all_planes)
#בחירת שותפים  לטיסה
                print("\nSelect Crew Members (by index, comma-separated):")
                crew_members = airport_utils.multi_select_from_list(airport_utils.AIRPORT.all_staff)


                new_flight = Flight(destination, origin, gate, departure_date, arrival_date,
                                    flight_id, flight_status, plane.id, [cm.id for cm in crew_members])
                airport_utils.AIRPORT.all_flights.append(new_flight)

                for cm in crew_members:
                    if isinstance(cm, Pilot) or isinstance(cm, AirAttendant):
                        cm.flight_id = new_flight.flight_id
                print("Flight created successfully.")
                return  # Go back to flight management menu

            except ValueError as ve:
                print(f"Invalid input: {ve}")
            except Exception as e:
                print(f"Error: {e}")

            retry = input("Try again? (y/n): ").lower()
            if retry != 'y':
                return


    @property
    def workers_in_section(self):
        return self._workers_in_section

    @workers_in_section.setter
    def workers_in_section(self,value):
        self._workers_in_section= value

    @property
    def section(self):
        return self._section

    @section.setter
    def section(self,value):
        self._section=value

    # הפיכה של האובייקט למילון כדי שיכנס לקובץ יפה יפה

    def to_dict(self) -> dict:
        data= super().to_dict()
        data.update( {
            "section": self.section.value,
            "workers_in_section":  self.workers_in_section,
            "type": "ShiftManager"
        })
        return data

    # מתודה סטטית של הפיכה חזרה ממילון לאובייקט כדי שיקרא מהקובץ
    @classmethod
    def from_dict(cls, data: dict) -> 'ShiftManager':
        # workers = [e for e in utils.AIRPORT.all_employees if e.id in data["workers_in_section"]]
        workers=[]
        if not data["workers_in_section"]  or  all(isinstance(item, int) for item in data["workers_in_section"]):
            workers= data["workers_in_section"]


        return cls(
            id=data["id"],
            first_name=data["first_name"],
            last_name=data["last_name"],
            age=data["age"],
            phone_number=data["phone_num"],
            employee_num=data["employee_num"],
            is_on_shift=data["is_on_shift"],
            section=Sections(data["section"]),
            # workers_in_section=[utils.deserialize_employee(w) for w in data["workers_in_section"]]
            workers_in_section= workers
        )

