from __future__ import annotations
import os

import json
import traceback
from net_bug import airport_utils
from net_bug.people.abstracts.employee import Employee
from net_bug.things.plane import Plane
from net_bug.things.plane_ticket import PlaneTicket

#המחלקה הכי חשובה וואואוו
#מחלקת דשה תעופה
class AirPort:
    #משתנה גלובלי שכל פעם עולה עם כל קניית גרטיס
    ticket_id=10000
    #חלק מהIMPORT נמצאים בתוך מתודות ולא בלמעלה של הקובץ כדי להימנע מcircular improts
    def __init__(self, name:str, location:str):
        from net_bug.people.client import Client
        from net_bug.things.flight import Flight

        self._name= name #netbug
        self._location= location #tlv
#מאתחל את כל הרשימות לריקות כדי שבקריאה לקבצים הם פשוט יוספו
        self._tickets:list[PlaneTicket] =[]
        self._all_staff: list[Employee] =[]
        self._all_planes: list[Plane] =[]
        self._all_flights: list[Flight] =[]
        self._all_clients: list[Client] =[]

        self._duty_free_items:dict= {
            "Perfume (Chanel No.5)": 120,
            "Whiskey (Johnnie Walker Black)": 45,
            "Chocolate Box (Lindt)": 25,
            "Sunglasses (Ray-Ban)": 150,
            "Cigarettes (Marlboro carton)": 55,
            "Luxury Watch (Fossil)": 180,
            "Travel Pillow": 20,
            "Power Bank": 35,
            "Designer Wallet (Guess)": 85,
            "Necklace (Swarovski)": 95,
            "Hand Cream Set (L'Occitane)": 40,
            "Lipstick (Dior)": 38,
            "Bluetooth Earbuds": 60,
            "Mini Liquor Set": 30,
            "Scented Candles (Yankee)": 28
        }

#מעלה את המשתנה הגלובלייי
    @classmethod
    def more_ticket_has_been_created(cls):
        cls.ticket_id += 1
        return cls.ticket_id

#בודק שהכל מאותחל בשביל דיבגינג וזה
    def all_lists_initialized(self) -> bool:
        return all([
            bool(self._tickets),
            bool(self._all_staff),
            bool(self._all_planes),
            bool(self._all_flights),
            bool(self._all_clients),
        ])

    #מדפיס את לוח הטיסות זה יוצא ממש יפה תסתכל
    def print_flight_schedule(self):
        print(f"┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓")
        print(f"┃░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░𝔽𝕝𝕚𝕘𝕙𝕥𝕤░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░┃")
        print(f"┃                                                                        ┃")
        for i in range(len(self.all_flights)):
            print(
                f"┃ {self.all_flights[i].flight_id:<5} ┇ {self.all_flights[i].destination.value:<5} ┇  {self.all_flights[i].departure_date.strftime('%H:%M'):<5} "
                f"┇ {self.all_flights[i].origin.value:<5} ┇ {self.all_flights[i].arrival_date.strftime('%H:%M'):<5} ┇ {self.all_flights[i].flight_status:<5}   ┃")

        print(f"┃                                                                        ┃")
        print(f"┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛")

    def __str__(self):
        employee_str = "\n    ".join(str(emp) for emp in self._all_staff) if self._all_staff else "No employees"

        return (
            f"Airport(name={self._name}, location={self._location},\n"
            f"  tickets={len(self._tickets)} tickets,\n"
            f"  staff={len(self._all_staff)} employees, {employee_str}\n"
            f"  planes={len(self._all_planes)} planes,\n"
            f"  flights={len(self._all_flights)} flights,\n"
            f"  clients={len(self._all_clients)} clients,\n"
            f"  duty_free_items={len(self._duty_free_items)} items)"
        )



#propertiess!!!!
    @property
    def name(self) -> str:
        return self._name

    @name.setter
    def name(self, value: str):
        self._name = value

    @property
    def location(self) -> str:
        return self._location

    @location.setter
    def location(self, value: str):
        self._location = value

    @property
    def tickets(self) -> list:
        return self._tickets

    @tickets.setter
    def tickets(self, value: list):
        self._tickets = value

    @property
    def all_staff(self) -> list:
        return self._all_staff

    @all_staff.setter
    def all_staff(self, value: list):
        self._all_staff = value

    @property
    def all_planes(self) -> list:
        return self._all_planes

    @all_planes.setter
    def all_planes(self, value: list):
        self._all_planes = value

    @property
    def all_flights(self) -> list:
        return self._all_flights

    @all_flights.setter
    def all_flights(self, value: list):
        self._all_flights = value

    @property
    def all_clients(self) -> list:
        return self._all_clients

    @all_clients.setter
    def all_clients(self, value: list):
        self._all_clients = value

    @property
    def duty_free_items(self):
        return self._duty_free_items

    @duty_free_items.setter
    def duty_free_items(self, value):
        self._duty_free_items = value



#המתודות הכי יפות בכל הפרוייקט כל כך יפות שבא לך להחזיק את הראש שלהן מתחת למים ולחכות עד שאין בועות יותר

#המתודות של הכתיבה לקובץ
    #זה בעצם הופך את כל הרשימות למילונים וכותב אותן לקובץ
    def save_to_files(self):
        import os
        os.makedirs("Files", exist_ok=True)

#לעדכן את המשתנה הגלובלי בשגה תעופה כדי שלא יהיו כפילויות או גליצ'ים במידע
        airport_utils.register_airport(self)

        try:
            # זה המידע הבסיסי
            with open("Files/airport_info.txt", "w", encoding="utf-8") as f:
                f.write(f"{self._name}\n")
                f.write(f"{self._location}\n")

            # שומר כל רשימה שורה בשורה
            def write_list_to_file(filename, items):
                with open(filename, "w", encoding="utf-8") as f:
                    for item in items:
                        print(f"Serializing: {item.to_dict()}")
                        f.write(json.dumps(item.to_dict()) + "\n")

#קורא למתודה ההיא
            write_list_to_file("Files/current_tickets.txt", self._tickets)
            write_list_to_file("Files/all_staff.txt", self._all_staff)
            write_list_to_file("Files/all_planes.txt", self._all_planes)
            write_list_to_file("Files/all_flights.txt", self._all_flights)
            write_list_to_file("Files/all_clients.txt", self._all_clients)

            # הדיוטי פרי מקבל יחס מיוחד כי הוא לא עשה בעיות בטסטים
            with open("Files/duty_free_items.txt", "w", encoding="utf-8") as f:
                f.write(json.dumps(self.duty_free_items))

        except Exception as e:
            print("Error while saving to files:", e)
            traceback.print_exc()

#המתודה האחראית על קריאה מקבצים
    @staticmethod
    def load_from_files():
        from net_bug.things.flight import Flight
        from net_bug.people.client import Client
        #איזה כיף זה ייבוא מעגלי

#הוא קודם קורא אותם ויוצר מערך של השורה ליצור לאובייקט
        def read_lines_as_dicts(filename):
            items = []
            try:
                with open(filename, "r", encoding="utf-8") as f:
                    for line in f:
                        if line.strip():
                            items.append(json.loads(line.strip()))
            except FileNotFoundError:
                pass
            return items

        try:
            # Basic info
            if not os.path.exists("Files/airport_info.txt"):
                raise FileNotFoundError("No saved airport info found.")

            with open("Files/airport_info.txt", "r", encoding="utf-8") as f:
                name = f.readline().strip()
                location = f.readline().strip()

            current_ticket_dicts = read_lines_as_dicts("Files/current_tickets.txt")
            staff_data = read_lines_as_dicts("Files/all_staff.txt")
            planes_data = read_lines_as_dicts("Files/all_planes.txt")
            flights_data = read_lines_as_dicts("Files/all_flights.txt")
            clients_data = read_lines_as_dicts("Files/all_clients.txt")

            try:
                with open("Files/duty_free_items.txt", "r", encoding="utf-8") as f:
                    print("loading duty items..")
                    duty_free_items = json.loads(f.read().strip())
            except FileNotFoundError:
                duty_free_items = {}
#המון דיבגיםם
            print("loading staff...")
            print("staff_data contents:", staff_data)
            for i, emp in enumerate(staff_data):
                print(f"{i}: {type(emp)} — {emp}")

            all_staff= []
            for emp_data in staff_data:
                emp_type = emp_data.get("type")
                emp_class = airport_utils.EMPLOYEE_TYPE_MAP.get(emp_type)
                if emp_class:
                    all_staff.append(emp_class.from_dict(emp_data))
                else:
                    print(f"Unknown employee type: {emp_type}, skipping.")
            print("loaded staff...")
            print("loading planes...")
            all_planes = [Plane.from_dict(p) for p in planes_data]
            print("loading flights...")
            all_flights = [Flight.from_dict(f) for f in flights_data]
            print("loading clients...")
            all_clients = [Client.from_dict(c) for c in clients_data]
            print("loading tickets...")
            current_tickets = current_ticket_dicts


#פה ההוספה של כל אחד מהמערכים החדשים והרעננים לאובייקט דשה תעופה שעכשיו עובר לairport_utils
            airport = AirPort(name=name, location=location)
            airport.current_tickets = current_tickets
            airport.all_staff = all_staff
            airport.all_planes = all_planes
            airport.all_flights = all_flights
            airport.all_clients = all_clients
            airport.duty_free_items = duty_free_items

            return airport

        except Exception as e:
            print(f"Error: {e}")
            traceback.print_exc()
            print("Loading failed. Creating new airport.")
            return AirPort(name="NetBug", location="TLV")

