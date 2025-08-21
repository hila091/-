from net_bug.people.pilot import Pilot
from typing import Optional


class Plane:
    #מחלקת מטוססססס
    #הוא מחיזק את כל האינופרציה על המטוס כמו מספר המושבים הריקים המשקל של כל המטוס כדי לחשב את המשקל המותר של מזוודה אחר כך וכו
    def __init__(self, id:int, rows_num:int , weight:float, percent:int,pilots: list[Pilot] =None ):
        self._id= id
        self._num_of_rows= rows_num
        self._empty_seats= rows_num*9
        self._pilots=pilots if pilots else []
        self._total_weight= weight
        self._baggage_weight_percent=percent
        self._all_seats: dict = self.create_seats()


#פה מקבלים את כמות האנשים בכל מחלקה (עסקים או תיירים)ומחשבים את מחיר המזוודה לכל סוג
    def calc_baggage_weight_kg(self, passengers_in_business:int,  passengers_in_economy:int):

        # calculate total available baggage weight
        total_baggage_weight:float= self._total_weight * (self._baggage_weight_percent /100)

        #first class get two suitcases
        total_baggage_units:int = passengers_in_economy +(passengers_in_business*2)

        #avrage kg per unit of baggage plus safety mesures\limits
        weight_per_baggage:float= total_baggage_weight/total_baggage_units -10

        #adjust to each class
        economy_per_bag:float= weight_per_baggage-8
        business_per_bag:float= weight_per_baggage+2

        return business_per_bag,economy_per_bag


#המתודה יוצרת את המילון של המושבים שנראית ככה:  { "1A": None, "1B": None, ... }
    def create_seats(self):
        # Should create seat dict, e.g. { "1A": None, "1B": None, ... }
        seats = {}
        seat_letters = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I']
        for row in range(1, self._num_of_rows + 1):
            for letter in seat_letters:
                seat_id = f"{row}{letter}"
                seats[seat_id] = None  # None אומר שהכיסא ריק וכשמביאים למישהו כיסא אז הופכים את זה לתז שלו או אובייקט
        return seats

    # הפיכה של האובייקט למילון כדי שיכנס לקובץ יפה יפה
#צריך לשים לב שכל האובייקטים שמשוכלים צריכים גם הם להיות מומרים למילון
    def to_dict(self):

        return {
            "id": self.id,
            "rows_num": self.num_of_rows,
            "empty_seats": self.empty_seats,
            # "pilots": [pilot.to_dict() for pilot in self._pilots] if self.pilots else None,
            "pilots": [pilot.to_dict() for pilot in self.pilots] if self.pilots else None,
            "total_weight": self.total_weight,
            "baggage_weight_percent": self.baggage_weight_percent,
            "all_seats": self.all_seats  #  seats are simple dict
        }

    # מתודה סטטית של הפיכה חזרה ממילון לאובייקט כדי שיקרא מהקובץ
    #האובייקטים המוכלךים צריכים הם בעצמם להיות מומרים קודם לאובייקטים
    @classmethod
    def from_dict(cls, data: dict):

        pilots_data = data.get("pilots")
        pilots = [Pilot.from_dict(p) for p in pilots_data] if pilots_data else []

        plane = cls(
            id=data["id"],
            rows_num=data["rows_num"],
            pilots=pilots,
            weight=data["total_weight"],
            percent=data["baggage_weight_percent"]
        )
        plane._empty_seats = data.get("empty_seats", plane._empty_seats)
        plane._all_seats = data.get("all_seats", {})
        return plane

    #פרופרטיססססס!!!!!

    @property
    def all_seats(self):
        return self._all_seats

    @property
    def id(self):
        return self._id

    @property
    def num_of_rows(self):
        return self._num_of_rows

    @property
    def empty_seats(self):
        return self._empty_seats

    @empty_seats.setter
    def empty_seats(self, num:int):
        self._empty_seats-=num
        #כל פעם שמכניסים את כמות האנשים שונספו  למטוס יורד כמות המקומות הריקים

    @property
    def pilots(self):
        return self._pilots

    @pilots.setter
    def pilots(self, pilots:list):
        self._pilots = pilots

    @property
    def total_weight(self):
        return self._total_weight

    @total_weight.setter
    def total_weight(self, weight:float):
        self._total_weight = weight

    @property
    def baggage_weight_percent(self):
        return self._baggage_weight_percent

    @baggage_weight_percent.setter
    def baggage_weight_percent(self, percent:int):
        self._baggage_weight_percent = percent
