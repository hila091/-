import re
from net_bug import airport_utils
from net_bug.people.abstracts.employee import Employee
from net_bug.people.abstracts.flight_attendant import FlightAttendant
from net_bug.people.client import Client
from net_bug.things.air_port import AirPort
from net_bug.things.enums.flight_status import FlightStatus
from net_bug.things.enums.sections import Sections
from net_bug.things.flight import Flight
from net_bug.things.plane_ticket import PlaneTicket

#מחלקת דיללת קרערע היידה
class GroundAttendant(Employee, FlightAttendant):
    def __init__(self, id: int, first_name: str, last_name: str, age: int, phone_num: str,
                   employee_num: int, is_on_shift: bool,section: Sections):
        super().__init__(id, first_name, last_name, age, phone_num,
                       employee_num, is_on_shift)
        self._section = section

#פה הדיילת מדברת עם הלקוח דרך התר=פריט שלו ועוזרת לו לקנוצ כרטיס
    def customer_service(self):
        # דיילת קרקע צריכה לקבל את הנתונים של הלקוח ואז ליצור לקוח חדש וממנו ליצור כרטיס טיסה חדש ולעדכן לו אותו
        print("Hello, welcome to NetBug Airport! We are glad you chose us. Here is the flight schedule.\n")
        airport_utils.AIRPORT.print_flight_schedule()
        # פעולה סטטית שיש בשדה תעופה מקבלת מערך טיסות של הדיילת ומדפיסה אותם

        while True:
            # הלולאה הזאת ממשיכה כל עוד לא מצאנו טיסה שקיימת או שהיא קיימת
            # אבל מספר האנשים שהוא רוצה להכניס למטוס גדולה מידי ואין מקום במטוס
            print("\n Please enter the flight number you would like to board")
            while True:
                try:
                    choice: str = input()  # קולט את המספר טיסה
                    if choice =="q": return None # בכל שלב ניתן לצאת מהמערכת
                    else :
                       selected_flight :Flight = self.verification(choice) # אם הטיסה קיימת הוא יחזיר את האובייקט של הטיס אם לא יחזיר none
                       if selected_flight is None:  # בודק האם הטיסה קיימת
                         raise ValueError( f"{choice} is not a flight num that we have, please try again.")  # מכין הודעת אקספשן למקרה של חריגה
                       break  # אם תקין יוצאים מהלולאה
                except ValueError as e:
                    print(e)  # מדפיס את החריגה אם יש חריגה

            print(f"            flight number : {choice}                       ")

            plane= airport_utils.plane_lookup(selected_flight.plane_id)
            if plane.empty_seats == 0 : # במקרה ואין מספיק מקומות פנויים בשביל הלקוח
                print("I'm sorry, it looks like we don't have enough seats available on this flight.\n")
                while True:
                    try:
                        answer = input("Would you like to choose a different flight? (Y/N): ")
                        if answer in ("Y", "y", "yes", "Yes"):
                            break
                        elif answer in ("N", "n", "No", "no","q","Q" ):
                            return None
                        else:
                            raise ValueError("This is a yes or no question, please try again")
                    except ValueError as e:
                        print(e)
            else :
                break

        # מתחיל איטרציה לפי מספר האנשים
        print("---------------------------------------------------------")
        # ------------------------------------------------------------------------------------------ first_name
        while True:
            try:
                first_name = input("Enter first name: ").strip()
                if not re.fullmatch(r'^[a-zA-Z]+$', first_name):
                    raise ValueError( "You can only enter characters that include English letters in this field.")
                break
            except ValueError as e:
                print(e)
        # ------------------------------------------------------------------------------------------ last_name
        while True:
            try:
                last_name = input("Enter last name: ")
                if not re.fullmatch(r'^[a-zA-Z]+$', last_name):
                    raise ValueError( "You can only enter characters that include English letters in this field.")
                break
            except ValueError as e:
                print(e)
        # ------------------------------------------------------------------------------------------ phone_num
        while True:
            try:
                phone_num = input("Enter your phone number: ")
                if not phone_num.isdigit():
                    raise ValueError("You can only enter numbers in this field.")
                break
            except ValueError as e:
                print(e)
        # ------------------------------------------------------------------------------------------ citizenship
        while True:
            try:
                citizenship = input("Enter your citizenship: ")
                if not re.fullmatch(r'^[a-zA-Z]+$', citizenship):
                    raise ValueError( "You can only enter characters that include English letters in this field.")
                break
            except ValueError as e:
                print(e)
        # ------------------------------------------------------------------------------------------ id
        while True:
            try:
                id = input("Enter your id: ")
                if not id.isdigit():
                    raise ValueError("You can only enter only numbers in this field.")
                break
            except ValueError as e:
                print(e)
        # ------------------------------------------------------------------------------------------ age
        while True:
            try:
                age = input("Enter your age: ")
                if not age.isdigit():
                    raise ValueError("You can only enter only numbers in this field.")
                break
            except ValueError as e:
                print(e)
        # ------------------------------------------------------------------------------------------ passport_num
        while True:
            try:
                passport_num = input("Enter passport number: ")
                if not passport_num.isdigit():
                    raise ValueError("You can only enter only numbers in this field.")
                break
            except ValueError as e:
                print(e)
        # ------------------------------------------------------------------------------------------ is_in_business_class
        while True:
            try:
                answer = input("Would you like to be in the business class? (Y/N): ")
                if answer in ("Y", "y", "yes", "Yes"):
                    is_in_business_class = True
                    break
                elif answer in ("N", "n", "No", "no"):
                    is_in_business_class = False
                    break
                else:
                    raise ValueError("This is a yes or no question, please try again")
            except ValueError as e:
                print(e)
        # ------------------------------------------------------------------------------------------ health_notes
        health_notes = input("is there anything important regarding allergies or disabilities we need to know? ")
        print("---------------------------------------------------------")
        print(f"hi {first_name} {last_name}! we are preparing your flight ticket...")

        new_client = Client(int(id), first_name, last_name, int(age), phone_num, passport_num, citizenship, health_notes, is_in_business_class)

        airport_utils.AIRPORT.all_clients.append(new_client)

        ticket_id = AirPort.more_ticket_has_been_created()
        seats_name = self.find_and_take_free_seat(plane,new_client.id)  # מחזיר את המושב הפנוי הבא
        if not seats_name:
            print("no seats name")
        his_plane_ticket = PlaneTicket(first_name, last_name, int(id), int(passport_num), ticket_id,
                                       is_in_business_class,
                                       selected_flight.destination.value, selected_flight.origin.value, seats_name,
                                       selected_flight.gate,
                                       selected_flight.flight_id, selected_flight.arrival_date,
                                       selected_flight.departure_date)

        new_client.plane_ticket = his_plane_ticket
        new_client.plane_ticket.print_ticket()
        airport_utils.AIRPORT.current_tickets.append(his_plane_ticket)
        print("Your ticket is ready! Have a pleasant flight • • • ✈\n")

        # מעדכן את כמות המקומות הפנויים באותו מטוס
        plane.empty_seats=1
        print("\n✿ Looks like we're done, enjoy your vacation ✿\n")
        return new_client


    def verification(self, flight_num: str):
        #פעולה שמחזירה את הטיסה אם היא מוצאת אותה ומחזירה null אם לא

        for flight in airport_utils.AIRPORT.all_flights:
            if flight.flight_id == int(flight_num):
                return flight
        return None

    def find_and_take_free_seat(self,plane ,id) :
       all_seats: dict = plane.all_seats # תופס מהטיסה שהוא בחר את המטוס וממנו את המושבים שבו
       for seat_id, value in all_seats.items():
            if value is None:  # אם המושב פנוי
                all_seats[seat_id] = id  # כשאני תופסת את המושב אני אכניס את התז של אותו אדם שיושב שם
                return seat_id   # מחזירים את שם המושב
            return None  # אם אין מושבים פנויים למרות שבדקנו מההתחלה אז אין מצב שהוא יגיע לפה


    def flight_status_update(self):
        # כאן תהיה פעולה שמאפשרת לדיילת לבחור טיסה ולעדכן את הסטטוס טיסה שלה
        while True:
            # הלולאה הזאת ממשיכה כל עוד לא מצאנו טיסה שקיימת או שהיא קיימת
            print("\n Please enter the flight number you would like to board")
            while True:
                try:
                    choice: str = input()  # קולט את המספר טיסה
                    if choice == "q":
                        return None  # בכל שלב ניתן לצאת מהמערכת
                    else:
                        selected_flight: Flight = self.verification(choice)
                        # אם הטיסה קיימת הוא יחזיר את האובייקט של הטיס אם לא יחזיר none
                        if selected_flight is None:  # בודק האם הטיסה קיימת
                            raise ValueError(
                                f"{choice} is not a flight num that we have, please try again.")  # מכין הודעת אקספשן למקרה של חריגה
                        break  # אם תקין יוצאים מהלולאה
                except ValueError as e:
                    print(e)  # מדפיס את החריגה אם יש חריגה

            print(f"            flight number : {choice}                       ")

            print("You can choose the desired flight status from the following options:")
            print(" 1. On Time")
            print(" 2. Delayed")
            print(" 3. Cancelled")
            print(" 4. Scheduled")
            print(" 5. Departed")
            print(" 6. Arrived")
            print(" 7. Diverted")
            print(" 8. Boarding")
            choice = input("Choose an option: ")
            if choice == "1":
                selected_flight.flight_status = FlightStatus.ON_TIME.value
                print("Flight status changed successfully!")
            elif choice == "2":
                selected_flight.flight_status  = FlightStatus.DELAYED.value
                print("Flight status changed successfully!")
            elif choice == "3":
                selected_flight.flight_status = FlightStatus.CANCELLED.value
                print("Flight status changed successfully!")
            elif choice == "4":
                selected_flight.flight_status = FlightStatus.SCHEDULED.value
                print("Flight status changed successfully!")
            elif choice == "5":
                selected_flight.flight_status = FlightStatus.DEPARTED.value
                print("Flight status changed successfully!")
            elif choice == "6":
                selected_flight.flight_status = FlightStatus.ARRIVED.value
                print("Flight status changed successfully!")
            elif choice == "7":
                selected_flight.flight_status = FlightStatus.DIVERTED.value
                print("Flight status changed successfully!")
            elif choice == "8":
                selected_flight.flight_status = FlightStatus.BOARDING.value
                print("Flight status changed successfully!")
            elif choice == 'q':
                break
            else:
                print("Invalid choice. Please try again.")



    def view_flight_schedule(self):
        # פעולה שדרכה הדיילת מאפשרת צפיה בלוח טיסות
        # הפעולה הזאת כן באה משדה תעופה אבל היא נעשת על ידי דיילת קרקע
        AirPort.print_flight_schedule(airport_utils.AIRPORT)

    # הפיכה של האובייקט למילון כדי שיכנס לקובץ יפה יפה

    def to_dict(self):
        data = super().to_dict()
        data.update( {
            "section": self._section.value,
            "type": "GroundAttendant"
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
            section=Sections(data["section"])
        )



    @property
    def section(self):
        return self._section

    @section.setter
    def section(self, value):
        self._section = value