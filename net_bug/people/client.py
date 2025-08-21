from net_bug import airport_utils
from net_bug.people.abstracts.person import Person
from net_bug.things import air_port
import time
from net_bug.things.plane_ticket import PlaneTicket

class Client(Person):
    def __init__(self, id: int, first_name: str, last_name: str, age: int, phone_num: str, passport_num: str, citizenship: str, health_notes: str, is_in_business_class: bool):
        super().__init__(id, first_name, last_name, age, phone_num)
        self._plane_ticket = None
        self._passport_num = passport_num
        self._citizenship = citizenship
        self._health_notes = health_notes
        self._is_in_business_class = is_in_business_class


    def add_ticket(self, plane_ticket:PlaneTicket):
        self._plane_ticket= plane_ticket

    @property
    def passport_num(self):
        return self._passport_num

    @passport_num.setter
    def passport_num(self, value: str):
        self._passport_num = value

    @property
    def citizenship(self):
        return self._citizenship

    @citizenship.setter
    def citizenship(self, value: str):
        self._citizenship = value

    @property

    def health_notes(self):
        return self._health_notes

    @health_notes.setter
    def health_notes(self, value: str):
        self._health_notes = value

    @property
    def is_in_business_class(self) -> bool:
        return self._is_in_business_class

    @is_in_business_class.setter
    def is_in_business_class(self, value: bool):
        self._is_in_business_class = value

    @property
    def plane_ticket(self):
        return self._plane_ticket

    @plane_ticket.setter
    def plane_ticket(self, value: PlaneTicket):
        self._plane_ticket = value


    def pay(self, amount: float):
        print("\nProcessing payment...")
        time.sleep(1)
        print("PAYMENT SUCCESSFUL ✔ ")
        print(f"Amount: ${amount:.2f}")
        print("Thank you!\n")

    def go_to_duty_free(self):
        print("----DUTY FREE SHOP----")
        for product, price in airport_utils.AIRPORT.duty_free_items.items():
            print(f"{product} - {price}₪")

        amount: float = 0
        print("Please enter all the products you want to buy")
        print("When you're done, type 'done'")
        while True:
            choice: str = input()
            if choice.lower() == 'done':
                break
            amount += 0 # כאן מוציאים את המחיר של המוצר מהרשימה

        ok: str = input("Please enter 'OK' to pay by credit card: ")
        self.pay(amount)
        print("Have a good day!")

    def go_to_lounge(self):
        if self.is_in_business_class:
            print("Welcome to the lounge!"
                        "\nYou can eat or rest before your flight.."
                        "\nJust don't forget to board the plane!"
                        "\nEnjoy:)")
        else:
            print("You are not allowed to enter the lounge.")


    def __str__(self):
        pass

    def to_dict(self):
        print("DEBUG - Client.to_dict called with:")
        print(f"  plane_ticket type: {type(self.plane_ticket)}")

        base = super().to_dict()
        base.update({
            "passport_num": self.passport_num,
            "citizenship": self.citizenship,
            "health_notes": self.health_notes,
            "plane_ticket": self.plane_ticket.to_dict() if self.plane_ticket else None,
            "is_in_business_class": self.is_in_business_class,
        })
        return base

    @classmethod
    def from_dict(cls, data):
        # plane_ticket :PlaneTicket = PlaneTicket.from_dict(data["plane_ticket"]) if data["plane_ticket"] else None
        client = cls(
            id=data["id"],
            first_name=data["first_name"],
            last_name=data["last_name"],
            age=data["age"],
            phone_num=data["phone_num"],
            passport_num=data["passport_num"],
            citizenship=data["citizenship"],
            health_notes=data["health_notes"],
            is_in_business_class=data["is_in_business_class"]
        )
        client.__is_waiting_for_security_check = data.get("is_waiting_for_security_check", False)
        client.__is_went_to_the_gate = data.get("is_went_to_the_gate", False)
        return client

    def view_my_flight_ticket(self, client):
        pass

    def to_board_a_plane(self, securityGuard, airAttendant):
        print("Before boarding the plane you will have to go through a security check.")
        print("A security guard is on his way to you...")
        time.sleep(1)
        if not securityGuard.check_bag() or not securityGuard.body_check():
            return False
        print("You successfully passed the security guard's check!\n"
              f"You are now going to the gate named {self.plane_ticket.gate}")
        for i in range(3):
            time.sleep(0.5)
            print(".", end="")
        if not airAttendant.verification(self._plane_ticket.ticket_num):
            return False
        print(f"You can sit in your seat number {self.plane_ticket.seat_num}"
              " The flight attendant will announce the safety instructions shortly.\n")
        for i in range(3):
            time.sleep(0.5)
            print(".", end="")
        airAttendant.customer_service()
        time.sleep(3)
        for i in range(5):
            if i == 5:
                time.sleep(0.5)
                print("•", end="")
            else:
                time.sleep(0.5)
                print("✈", end="")
        print("It was fun, right? Yay, bye")
        time.sleep(5)
        return True


    def what_section_am_i(self, ground_attendant):
        return ground_attendant.section()

