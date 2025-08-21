import json
import os
from enum import Enum
from typing import Type

from net_bug.UI.main_ui import main_ui
from net_bug.people.abstracts.employee import Employee
from net_bug.people.air_attendant import AirAttendant
from net_bug.people.air_port_manager import AirPortManager
from net_bug.people.client import Client
from net_bug.people.ground_attendant import GroundAttendant
from net_bug.people.pilot import Pilot
from net_bug.people.security_guard import SecurityGuard
from net_bug.people.shift_manager import ShiftManager
from net_bug.things.air_port import AirPort
from net_bug.things.plane import Plane

# המודול utils הוא כלי עזר משותף לכל המערכת שלנו ומרכז פונקציות שימושימות כמו חיפוש אובייקטים
# מתוך שדה התעופהת שמירה וטעינה לקבצים ועוד.
# נועד לשמור על סדר בקוד ולמנוע כפילויות


# ---------------- other Helpers --------------------

#ממיר מילון לאובייקט עובד מתאים לפי השדה type
def deserialize_employee(data: dict) -> Employee:
    match data.get("type"):
        case "SecurityGuard":
            return SecurityGuard.from_dict(data)
        case "FlightAttendant":
            raise TypeError("Flight Attendant must be either Ground or Air.")
        case "AirAttendant":
            return AirAttendant.from_dict(data)
        case "GroundAttendant":
            return GroundAttendant.from_dict(data)
        case "Pilot":
            return Pilot.from_dict(data)
        case "ShiftManager":
            raise TypeError("Shift Manager shouldn't be in this list")
        case "AirPortManager":
            raise TypeError("Air Port Manager shouldn't be in this list")
        case _:
            raise ValueError(f"Unknown employee type: {data.get('type')}")



def safe_load(path, default):
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    return default

# ------------- Lookup functions -------------

EMPLOYEE_TYPE_MAP = {
    "ShiftManager": ShiftManager,
    "SecurityGuard": SecurityGuard,
    "Pilot": Pilot,
    "GroundAttendant": GroundAttendant,
    "AirAttendant": AirAttendant,
    "AirPortManager": AirPortManager
}
#משתנה גלובלי ששומר את האובייקט של שדה התעופה למימוש בפונקציות החיפוש
AIRPORT = None

# #הפוונקציה שבאמת שומרת את האובייקט של שדה התעופה לשימוש בפונקציות החיפוש
def register_airport(airport):
    global AIRPORT
    AIRPORT = airport

#מחפש ומחזיר מטוס לפי מזהה id מתוך רשימת המטוסים של שדה התעופה
def plane_lookup(plane_id: int) -> Plane:
    for p in AIRPORT.all_planes:
        if p.id == plane_id:
            return p
    raise ValueError(f"Plane with id {plane_id} not found")

#מחפש ומחזיר עובד לפי מזהה מתוך רשימת העובדים
def employee_lookup(emp_id: int) -> Employee:
    for e in AIRPORT.all_employees:
        if e.id == emp_id:
            return e
    raise ValueError(f"Employee with id {emp_id} not found")


#מחפש ומחזיר לקוח לפי id מתוך רשימת הלקוחות
def client_lookup(client_id: int) -> Client:
    for c in AIRPORT.all_clients:
        if c.id == client_id:
            return c
    raise ValueError(f"Client with id {client_id} not found")

#-------------------helpers--------------------

def select_enum(enum_class: Type[Enum]):
    enum_list = list(enum_class)
    for i, e in enumerate(enum_list, 1):
        print(f"{i}. {e.value}")
    while True:
        try:
            choice = int(input("Choose an option: "))
            if 1 <= choice <= len(enum_list):
                return enum_list[choice - 1]
        except ValueError:
            print("Invalid choice.")

@staticmethod
def select_from_list(items):
    for i, item in enumerate(items):
        print(f"{i+1}. {item}")
    while True:
        try:
            choice = int(input("Choose by index: "))
            if 1 <= choice <= len(items):
                return items[choice - 1]
        except ValueError:
           print(" Invalid choice.")

@staticmethod
def multi_select_from_list(items):
    for i, item in enumerate(items):
        print(f"{i+1}. {item}")
    nums = input("Enter the numbers you want (e.g., 1,3,5): ")
    selected = []
    try:
        for ix in nums.split(","):
            selected.append(items[int(ix.strip()) - 1])
    except ValueError:
        print(" One or more of the nums were invalid.")
    return selected


def start():
    #פה מוגדר המשתנה שדה תעופה שבו משתמש כל הפרוייקט הוא מאותחל קודם כל בגל הקבצים
    global AIRPORT
    AIRPORT= AirPort.load_from_files()
    print(" | ".join(str(emp) for emp in AIRPORT.all_staff))
    #create manager
   #  air_port_manager:AirPortManager= AirPortManager(1,"Ahmadinejad",
   #      "Cohen", 34,"05333333333",
   #      1,True,"potato!")
   # # #add only if not added
   #  if AIRPORT is not None :
   #       AIRPORT.all_staff.append(air_port_manager)
    #למקרה שהוא לא מאותחל כמו שצריך
    if AIRPORT is None:
        raise RuntimeError("AIRPORT not initialized")

# פה מתחיל כל התפריטים
    main_ui()

