from datetime import datetime

from net_bug.people.client import Client
from net_bug.things.enums import destinations
from net_bug.things.enums.destinations import Destinations
from net_bug.things.enums.flight_status import  FlightStatus

#מחלקת טיסהההההה
#פה מוחזק המידע על כל הטיסהת כמו מטוס, שעת יציאה , לקוחות, יעד וכו'
class Flight:
    def __init__(self, destination: Destinations, origin: Destinations, gate:str,
                 departure_date:datetime, arrival_date:datetime, id:int,
                 flight_status: FlightStatus, plane_id:int, crew_members_id:list[int], passengers:list[Client] =None):
        self._flight_id= id
        self._plane_id= plane_id
        self._destination= destination
        self._origin=origin
        self._gate= gate
        self._departure_date= departure_date
        self._arrival_date= arrival_date
        self._flight_status= flight_status
        self._crew_members_id= crew_members_id
        self._passengers= passengers

#כמה זמן הטיסה
    def duration(self):
        #will output a timedelta object
        return self._arrival_date - self._departure_date

#אםשר להוסיף עוד אנשים ללטיסה
    def can_add_passenger(self):
        from net_bug.airport_utils import plane_lookup

        plane=plane_lookup(self.plane_id)
        return plane.empty_seats>0

#מחשב כמה אנשים יש בכל מחלקה
    def calc_passenger_in_classes(self):
        passengers_in_business = passengers_in_economy = 0

        for p in self._passengers:
            if p.is_in_business:
                passengers_in_business+=1
            else:
                passengers_in_economy+=1
        return passengers_in_business, passengers_in_economy

#מחשב את המחיר של הטיסה לפי אורך הטיסה בשבעו ולפי המחיר של המזוודה
    def price(self) :
        from net_bug.airport_utils import plane_lookup

        per_one_hour:int =1000
        per_one_kg:int =4
        flight_hours=self.duration()
        passengers_in_buisness, passengers_in_economy= self.calc_passenger_in_classes()
        plane= plane_lookup(self.plane_id)
        total_price_business:float = (flight_hours*per_one_hour +
                                      plane.calc_baggage_weight_kg(passengers_in_buisness,passengers_in_economy)[0]*per_one_kg)
        total_price_economy:float = (flight_hours*per_one_hour +
                                     plane.calc_baggage_weight_kg(passengers_in_buisness,passengers_in_economy)[1]*per_one_kg)


        return total_price_business, total_price_economy

    # הפיכה של האובייקט למילון כדי שיכנס לקובץ יפה יפה

    def to_dict(self):
        return {
            "id": self.flight_id,
            "plane_id": self.plane_id,
            "destination": self.destination.value,
            "origin": self.origin.value,
            "gate": self.gate,
            "departure_date": self.departure_date.isoformat(),
            "arrival_date": self.arrival_date.isoformat(),
            "flight_status": self.flight_status.value,
            "crew_member_ids": self.crew_members_id if self.crew_members else None,
            "passenger_ids": [p.id for p in self.passengers] if self.passengers else []

        }

    # מתודה סטטית של הפיכה חזרה ממילון לאובייקט כדי שיקרא מהקובץ

    @classmethod
    def from_dict(cls, data: dict):
        from net_bug.airport_utils import client_lookup
        # plane_lookup: function that takes plane_id and returns a Plane object
        # employee_lookup: function that takes id and returns an Employee
        # client_lookup: function that takes id and returns a Client
        #
        return cls(
            destination=Destinations(data["destination"]),
            origin=Destinations(data["origin"]),
            gate=data["gate"],
            departure_date=datetime.fromisoformat(data["departure_date"]),
            arrival_date=datetime.fromisoformat(data["arrival_date"]),
            id=data["id"],
            flight_status=FlightStatus(data["flight_status"]),
            plane_id=data["plane_id"],
            crew_members_id= data["crew_member_ids"] if data["crew_member_ids"] else [],
            passengers=[client_lookup(cId) for cId in data["passenger_ids"]]
        )

    def __str__(self):
        return (f"Flight {self._flight_id} | {self._origin.name} → {self._destination.name} | "
                f"Gate: {self._gate} | Departure: {self._departure_date} | Arrival: {self._arrival_date} | "
                f"Status: {self._flight_status.name} | Plane id: {self._plane_id} | "
                f"Crew Members: {len(self._crew_members_id)} | Passengers: {len(self._passengers) if self._passengers else 0}")

    @property
    def flight_id(self):
        return self._flight_id

    @flight_id.setter
    def flight_id(self, value):
        self._flight_id = value

    @property
    def plane_id(self):
        return self._plane_id

    @plane_id.setter
    def plane_id(self, plane:int):
        self._plane_id = plane

    @property
    def destination(self):
        return self._destination

    @destination.setter
    def destination(self, dest: destinations):
        self._destination = dest

    @property
    def origin(self):
        return self._origin

    @origin.setter
    def origin(self, origin: destinations):
        self._origin = origin

    @property
    def gate(self):
        return self._gate

    @gate.setter
    def gate(self, gate:str):
        self._gate = gate

    @property
    def departure_date(self):
        return self._departure_date

    @departure_date.setter
    def departure_date(self, departure:datetime):
        self._departure_date = departure

    @property
    def arrival_date(self):
        return self._arrival_date

    @arrival_date.setter
    def arrival_date(self, arrival:datetime):
        self._arrival_date = arrival

    @property
    def flight_status(self):
        return self._flight_status

    @flight_status.setter
    def flight_status(self, new_status: flight_status):
        self._flight_status = new_status

    @property
    def crew_members_id(self):
        return self._crew_members_id

    @crew_members_id.setter
    def crew_members(self, crew_members:list):
        self._crew_members_id = crew_members

    @property
    def passengers(self):
        return self._passengers

    @passengers.setter
    def passengers(self, passengers:list):
        self._passengers = passengers

