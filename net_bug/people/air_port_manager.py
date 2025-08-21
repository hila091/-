from getpass import getpass

from net_bug import airport_utils
from net_bug.people.abstracts.employee import Employee
from net_bug.people.air_attendant import AirAttendant
from net_bug.people.client import Client
from net_bug.people.ground_attendant import GroundAttendant
from net_bug.people.pilot import Pilot
from net_bug.people.security_guard import SecurityGuard
from net_bug.people.shift_manager import ShiftManager
from net_bug.things.air_port import AirPort
from net_bug.things.enums.flight_status import FlightStatus
from net_bug.things.enums.sections import Sections
from net_bug.things.flight import Flight

#מחלקת מנהל כללי
#יש לו יססמה מיוחדת
class AirPortManager(Employee):
    def __init__(self,id, first_name, last_name, age, phone_num, employee_num, is_on_shift, manager_password:str):
        super().__init__( id, first_name, last_name, age, phone_num, employee_num, is_on_shift)
        self.__manager_password= manager_password


#מוריד עובד ממערך העובדים הכללי בשדה
    def remove_employee(self,employee:Employee):

        airport_utils.AIRPORT.all_staff.remove(employee)
        print(f"{employee.first_name} {employee.last_name} successfully removed")


#משנה פרטים של טיסה
    def change_flight_dets(self, flight:Flight):
        while True:
            print("\nChoose detail to update:")
            print("1. Gate")
            print("2. Flight Status")
            print("3. Plane")
            print("4. Crew Members")
            print("q. Quit")
            update_choice = input("Your choice: ").lower()

            if update_choice == "1":
                new_gate = input("Enter new gate: ")
                flight.gate = new_gate

                print("Gate updated.")

            elif update_choice == "2":
                new_status = input("Enter new status :/\n"
                                   "ON_TIME,\n DELAYED,\n CANCELLED,\n  DEPARTED,\n "
                                   "ARRIVED,\n DIVERTED, \nBOARDING\n")
                if new_status == 'q':
                    continue
                flight.flight_status = FlightStatus[new_status.upper()]
                print("Flight status updated.")

            elif update_choice == "3":
                new_plane_id = input("Enter new plane ID: ")

                if new_plane_id == 'q':
                    continue

                plane = next((p for p in airport_utils.AIRPORT.all_planes if p.plane_id == new_plane_id), None)

                if plane:
                    flight._plane = plane
                    print("Plane updated.")

                else:
                    print("Plane not found.")

            elif update_choice == "4":
                print("\nCurrent crew members:")
                for i, c in enumerate(flight.crew_members):
                    print(f"{i + 1}. {c.first_name} {c.last_name} - {type(c).__name__}")

                print("\nWhat would you like to do?")
                print("a. Add existing crew member")
                print("b. Remove crew member")
                print("q. Back to previous menu")

                sub_choice = input("Your choice: ").lower()

                if sub_choice == "a":
                    try:
                        emp_num = int(input("Enter employee number to add: "))
                        new_member = next((e for e in airport_utils.AIRPORT.all_staff if e.employee_num == emp_num), None)

                        if not new_member:
                            print("Employee not found.")
                        elif new_member in flight.crew_members:
                            print("Employee is already in the crew.")
                        elif not new_member.is_on_shift:
                            print("Employee is not on shift.")
                        else:
                            flight.crew_members.append(new_member)
                            print(f"{new_member.first_name} {new_member.last_name} added to crew.")
                    except Exception as e:
                        print(f"Error: {e}")

                elif sub_choice == "b":
                    try:
                        index = int(input("Enter the number of the crew member to remove: ")) - 1
                        if 0 <= index < len(flight.crew_members):
                            removed = flight.crew_members.pop(index)
                            print(f"{removed.first_name} {removed.last_name} removed from crew.")
                        else:
                            print("Invalid selection.")
                    except Exception as e:
                        print(f"Error: {e}")

                elif sub_choice == "q":
                    continue
                else:
                    print("Invalid choice.")

            elif update_choice == "q":
                print("Returning to main menu.")
                break

            else:
                print("Invalid choice.")

#משנה נתונים של לקוח
    def change_client_dets(self, client: Client):
        while True:
            print(f"\nEditing Client: {client.first_name} {client.last_name}")
            print("1. First name")
            print("2. Last name")
            print("3. Age")
            print("4. Phone number")
            print("5. Passport number")
            print("6. Citizenship")
            print("7. Health notes")
            print("8. Business class (yes/no)")
            print("q. Quit")

            field = input("Which field do you want to change? ").lower()
            if field == "1":
                client.first_name = input("New first name: ")
            elif field == "2":
                client.last_name = input("New last name: ")
            elif field == "3":
                client.age = int(input("New age: "))
            elif field == "4":
                client.phone_num = input("New phone number: ")
            elif field == "5":
                client.passport_num = input("New passport number: ")
            elif field == "6":
                client.citizenship = input("New citizenship: ")
            elif field == "7":
                client.health_notes = input("New health notes: ")
            elif field == "8":
                client.is_in_business_class = input("Business class? (yes/no): ").lower() == "yes"
            elif field == "q":
                break
            else:
                print("Invalid choice.")

#משנה נתונים של עובד
    def change_employee_dets(self, emp:Employee):
        while True:
            print(f"\nEditing Employee: {emp.first_name} {emp.last_name} ({type(emp).__name__})")
            print("1. First name")
            print("2. Last name")
            print("3. Age")
            print("4. Phone number")
            print("5. Employee number")
            print("6. On shift (yes/no)")

            if isinstance(emp, Pilot):
                print("7. Assign Flight")
            elif isinstance(emp, AirAttendant):
                print("7. Assign Flight")
            elif isinstance(emp, SecurityGuard):
                print("7. Weapon Type")
            elif isinstance(emp, GroundAttendant):
                print("7. Section")
            elif isinstance(emp, ShiftManager):
                print("7. Section")
            elif isinstance(emp, AirPortManager):
                print("7. Manager Password")

            print("q. Quit")

            field = input("Which field do you want to change? ").lower()
            if field == "1":
                emp.first_name = input("New first name: ")
            elif field == "2":
                emp.last_name = input("New last name: ")
            elif field == "3":
                emp.age = int(input("New age: "))
            elif field == "4":
                emp.phone_num = input("New phone number: ")
            elif field == "5":
                emp.employee_num = int(input("New employee number: "))
            elif field == "6":
                emp.is_on_shift = input("On shift? (yes/no): ").lower() == "yes"
            elif field == "7":
                if isinstance(emp, Pilot) or isinstance(emp, AirAttendant):
                    flight_number = input("New FLight number: ")
                    if flight_number == 'q':
                        break
                    flight: Flight = next((f for f in airport_utils.AIRPORT.all_flights if f.flight_id == flight_number),
                                          None)
                    if not flight:
                        print("wrong flight number, try again")
                    else:
                        emp.flight = flight
                        print("Flight assigned successfully")
                        break
                elif isinstance(emp, SecurityGuard):
                    emp.weapon_type = input("New Weapon Type: ")
                    print("Weapon changed successfully")
                    break
                elif isinstance(emp, GroundAttendant) or isinstance(emp, ShiftManager):
                    emp.section = input("New Section: ")
                    print("Section changed successfully")
                    break
                elif isinstance(emp, AirPortManager):
                    current_pass = getpass("Enter your current password: ")
                    if current_pass == self.manager_password:
                        self.manager_password = getpass("Enter your new password")
                        print("Password changed successfully")
                        break
                    else:
                        print("incorrect password")
                else:
                    print("invalid field number")
            elif field == "q":
                break
            else:
                print("Invalid choice.")

#בודק סטטסוס של טיסה
    def check_flight_status(self, flight_num:str):
        flight:Flight= next(f for f in airport_utils.AIRPORT.all_flights if f.flight_id == flight_num)

        if not flight:
            print("Flight not found.")
        else:
            print(f"The flight status: {flight.flight_status}")

#להוסיף פריט לדיוטי פרי
    def add_duty_free_item(self,item, price):
        airport_utils.AIRPORT.duty_free_items.update({
            f"{item}" : price
        })

        #הפונקציה עצמה שמוסיפה את העובד לוקחת את כל הפרטים ורושמת אותו למערך
    @staticmethod
    def create_employee():
        while True:
            try:
                print("\nSelect the type of employee to create:")
                print("1. Shift Manager")
                print("2. Security Guard")
                print("3. Pilot")
                print("4. Ground Attendant")
                print("5. Air Attendant")
                print("Q. Cancel and return to main menu")

                choice = input("Enter your choice: ").strip()

                if choice.lower() == 'q':
                    print("Returning to main menu...")
                    break

                if choice not in {'1', '2', '3', '4', '5'}:
                    raise ValueError("Invalid option. Please choose a number between 1–5 or 'Q' to quit.")


                id = int(input("Enter ID: "))
                first_name = input("Enter first name: ")
                last_name = input("Enter last name: ")
                age = int(input("Enter age: "))
                phone = input("Enter phone number: ")
                emp_num = int(input("Enter employee number: "))
                is_on_shift_input = input("Is the employee on shift? (yes/no): ").strip().lower()
                is_on_shift = is_on_shift_input == 'yes'

                new_emp=None

                if choice == '1':
                    # ShiftManager
                    section = airport_utils.select_enum(Sections)
                    new_emp = ShiftManager(id, first_name, last_name, age, phone, emp_num, is_on_shift, section)

                elif choice == '2':
                    # SecurityGuard
                    weapon = input("Enter weapon type: ")
                    section = airport_utils.select_enum(Sections)
                    new_emp = SecurityGuard(id, first_name, last_name, age, phone, emp_num, is_on_shift, weapon, section)

                elif choice == '3':
                    # Pilot
                    airplane_type = input("Enter the type of airplane this pilot can fly: ")
                    new_emp = Pilot(id, first_name, last_name, age, phone, emp_num, is_on_shift, airplane_type)

                elif choice == '4':
                    # GroundAttendant
                    section = airport_utils.select_enum(Sections)
                    new_emp = GroundAttendant(id, first_name, last_name, age, phone, emp_num, is_on_shift, section)

                elif choice == '5':
                    # AirAttendant
                    in_flight_input = input("Is currently in flight? (yes/no): ").strip().lower()
                    is_in_flight = in_flight_input == 'yes'
                    new_emp = AirAttendant(id, first_name, last_name, age, phone, emp_num, is_on_shift, is_in_flight)

                print(f"\nEmployee created successfully: {new_emp}")
                airport_utils.AIRPORT.all_staff.append(new_emp)
                print("add to list")
                airport_utils.AIRPORT.save_to_files()
                print("save!")

            except ValueError as ve:
                print(f"Invalid input: {ve}")
            except Exception as e:
                print(f"An unexpected error occurred: {e}")

#פרופרטיססס
    @property
    def manager_password(self) -> str:
        return self.__manager_password

    @manager_password.setter
    def manager_password(self, new_password: str):
        #validation maybe
        self.__manager_password = new_password



    def to_dict(self):
        data = super().to_dict()
        data.update({
            # "air_port": self.air_port.to_dict() if self._air_port else None,
            "manager_password": self.manager_password,
            "type": "AirPortManager"
        })
        return data

    @classmethod
    def from_dict(cls, data):

        # air_port_data = data.get("air_port")
        # air_port_obj = AirPort.from_dict(air_port_data) if air_port_data else None
        #need to add lists later

        return cls(
            id=data["id"],
            first_name=data["first_name"],
            last_name=data["last_name"],
            age=data["age"],
            phone_num=data["phone_num"],
            employee_num=data["employee_num"],
            is_on_shift=data["is_on_shift"],
            manager_password=data["manager_password"]
        )