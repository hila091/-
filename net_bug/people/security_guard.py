from datetime import time
from random import random

from net_bug.people.abstracts.employee import Employee
from net_bug.things.enums.sections import Sections

#מחלקת מאבטח
class SecurityGuard(Employee):
    def __init__(self, id: int, first_name: str, last_name: str, age: int, phone_num: str,
                 employee_num: int, is_on_shift: bool, weapon_type: str, assigned_area: Sections):
        super().__init__(id, first_name, last_name, age, phone_num, employee_num, is_on_shift)
        self._weapon_type = weapon_type
        self._section = assigned_area

    @property
    def weapon_type(self):
        return self._weapon_type

    @weapon_type.setter
    def weapon_type(self, value):
        self._weapon_type = value

    @property
    def section(self):
        return self._section

    @section.setter
    def section(self, value):
        self._section = value


#בודק את התיקיםי של הלקוחות לפצצה מחזיר בוליאני


    def check_bag(self):
        #אולי לתת לו מקום לענות?
        print(f"{self._first_name} is checking passenger's bag...\n")
        time.sleep(1)

        print("'Are you carrying any sharp or dangerous items?'")
        answer = input() # זה לא באמת משנה כי כך או כך הוא יבדוק את התיק אז זה סתם בשביל חווית משתמש
        print("Opening the bag...")
        time.sleep(1)

        danger: int = random.randint(1, 10)
        if danger == 4:
            print("A knife was found in the bag!")
            print("Security alert! The passenger is being detained.\n")
            return False
        elif danger == 9:
            print("A BOMB was discovered in the bag!!!")
            print("EMERGENCY PROTOCOL ACTIVATED!\n")
            time.sleep(1)
            print("Bomb will explode in ")
            for i in range(5,0,-1):
                print(f"{i}...")
                time.sleep(1)
            print("BOOM! the bomb exploded!")
            print("Massive damage reported. Evacuation in progress.\n")
            return False
        else:
            print("Nothing suspicious. The bag is clean.")
            print("'You're good to go. Hava a safe flight!'\n")
        print("Bag check completed.\n")
        return True

#בדיקת גוף לראות אם יש חפצים חדים או שמהו
    def body_check(self):
        print(f"{self._first_name} is now performing a body check on the passenger...\n")
        time.sleep(1)
        print("'Do you have any metal objects on your body?'")
        suspicious: bool = False
        while True:
            try:
                answer = input()
                if answer in ("Y", "y", "yes", "Yes"):
                    suspicious = True
                    break
                elif answer in ("N", "n", "No", "no", "q"):
                    suspicious = False
                    break
                else:
                    raise ValueError("This is a yes or no question, please try again")
            except ValueError as e:
                print(e)
        if  suspicious:
            print("'security guard takes the object and confiscates it.'\n"
                  "'You will never see this object again.'")
        time.sleep(1)
        print("'Are you carrying any restricted items?'")
        suspicious =False
        while True:
            try:
                answer = input()
                if answer in ("Y", "y", "yes", "Yes"):
                    suspicious = True
                    break
                elif answer in ("N", "n", "No", "no", "q"):
                    suspicious = False
                    break
                else:
                    raise ValueError("This is a yes or no question, please try again")
            except ValueError as e:
                print(e)
        time.sleep(1)
        print("'Please stand still and raise your arms'")
        time.sleep(1)

        print("\nScanning...")
        finding: int = random.randint(1,10)
        if finding == 3:
            print("A small knife was detected near the waist")
            print("Security is handling the situation calmly\n")
            return False
        else:
            print("No suspicious items found")
            print("'You're clear. Thank you for your cooperation'\n")
        print("Body check complete")
        return True

#קורא פשוט ל2 מתודו הביטחון
    def security_check(self, Client):
        self.check_bag()
        self.body_check()

    # הפיכה של האובייקט למילון כדי שיכנס לקובץ יפה יפה

    def to_dict(self) -> dict:
        data= super().to_dict()
        data.update( {
            "weapon_type": self._weapon_type,
            "section": self.section.value,
            "type": "SecurityGuard"
        })
        return data


    # מתודה סטטית של הפיכה חזרה ממילון לאובייקט כדי שיקרא מהקובץ

    @classmethod
    def from_dict(cls, data: dict) -> 'SecurityGuard':
        return cls(
            id=data["id"],
            first_name=data["first_name"],
            last_name=data["last_name"],
            age=data["age"],
            phone_num=data["phone_num"],
            employee_num=data["employee_num"],
            is_on_shift=data["is_on_shift"],
            weapon_type=data["weapon_type"],
            assigned_area=Sections(data["section"]),
        )

    def __str__(self):
        return (super().__str__() +
                f", Weapon: {self.weapon_type}, Area: {self.section}")