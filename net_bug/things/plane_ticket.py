from datetime import datetime


class PlaneTicket :
    #מחלקת כרטיס טיסההההה
    #פה מוחזק מידע על הלקוח ועל הטיסה ביחד
    def __init__(self, first_name: str, last_name: str, id: int, passport: int, ticket_num: int, business_class: bool,
               destination: str,
               origin: str, seat_num: str, gate: str, flight_num: str, arrival_time: datetime, departure_time: datetime):
        self._first_name = first_name
        self._last_name = last_name
        self._id = id
        self._passport = passport
        self._ticket_num = ticket_num
        self._business_class = business_class
        self._destination = destination
        self._origin = origin
        self._seat_num = seat_num
        self._gate = gate
        self._flight_num = flight_num
        self._arrival_time = arrival_time
        self._departure_time = departure_time

#הפיכה של האובייקט למילון כדי שיכנס לקובץ יפה יפה
    def to_dict(self):
        print("DEBUG - PlaneTicket.to_dict called with:")
        print(f"  departure_time type: {type(self.departure_time)} -> {self.departure_time}")
        print(f"  arrival_time type: {type(self.arrival_time)} -> {self.arrival_time}")

        return {
            "first_name": self.first_name,
            "last_name": self.last_name,
            "id": self.id,
            "passport": self.passport,
            "ticket_num": self.ticket_num,
            "business_class": self.business_class,
            "destination": self.destination,
            "origin": self.origin,
            "seat_num": self.seat_num,
            "gate": self.gate,
            "flight_num": self.flight_num,
            "arrival_time": self.arrival_time.isoformat(),
            "departure_time": self.departure_time.isoformat()
        }

#מתודה סטטית של הפיכה חזרה ממילון לאובייקט כדי שיקרא מהקובץ
    #פה אם מסתכלים מקרוב אפשר לראות את המשמעות זולגת מהחיים
    @classmethod
    def from_dict(cls, data: dict):
        return cls(
            first_name=data["first_name"],
            last_name=data["last_name"],
            id=data["id"],
            passport=data["passport"],
            ticket_num=data["ticket_num"],
            business_class=data["business_class"] == True,
            destination=data["destination"],
            origin=data["origin"],
            seat_num=data["seat_num"],
            gate=data["gate"],
            flight_num=data["flight_num"],
            arrival_time=datetime.fromisoformat(data["arrival_time"]),
            departure_time=datetime.fromisoformat(data["departure_time"])
        )



    def print_ticket(self) -> None:

        #  כשכותבים {name:<70} המשמעות של זה היא שהמשתנה name מודפס בתוך שדה של 70 תווים
        # ואנחנו מיישרים אותו לשמאל כלומר זה לא רק יכניס את הערך זה גם יעצב את המיקום שלו
        # < שם את הערך בצד ימין ואת התווים האחרים בשמאל
        # < שם את הערך בצד שמאל ואת שאר התווים בצד ימין
        # ^ שם את המשתנה במרכז התווים
        #
        # אז עכשיו אפשר להשתמש בזה יהיה כיף כיופק

        clasType: str  # מה ששומר את הטקסט של המחלקת תיירים או עסקים
        if self.business_class:
            class_type = "𝑩𝒖𝒔𝒊𝒏𝒆𝒔𝒔 𝑪𝒍𝒂𝒔𝒔"
        else:
            class_type = "𝑬𝒄𝒐𝒏𝒐𝒎𝒚 𝑪𝒍𝒂𝒔𝒔"
        #                                  כאן יש 17 תווים                                 כאן יש 71 רווחים
        print(f"╭━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╮")
        print(
            f"┃░░𝔽𝕝𝕚𝕘𝕙𝕥 𝕋𝕚𝕔𝕜𝕖𝕥░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░┋░░𝗕𝗼𝗮𝗿𝗱𝗶𝗻𝗴 𝗣𝗮𝘀𝘀 ✈░┃")
        print(f"┃▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁┇▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁┃")
        print(f"┃                                                                       ┇                 ┃")
        print(
            f"┃ First Name : {self.first_name:<10} Last Name : {self.last_name:<10}  ID :{self.id:<9}         ┇ Flight : {self.flight_num:<7}┃")
        print(f"┃                                                                       ┇                 ┃")
        print(
            f"┃  Form :{self.origin:<15}                         To : {self.destination:<15}   ┇ GATE : {self.gate:<9}┃")
        print(f"┃        ───────────────────────────────────────────────►               ┇                 ┃")
        print(
            f"┃        {self.arrival_time.strftime('%Y-%m-%d %H:%M'):<5}                {self.departure_time.strftime('%Y-%m-%d %H:%M'):<5}               ┇ SEAT : {self.seat_num:<9}┃")
        print(f"┃                                                                       ┇                 ┃")
        print(f"┃ ⎥█⎪▌█▕▐⎪▍▎║█⎪▌ {class_type:<25}           Passport :{self.passport:<11}┇     │▌║│┃▌║│┃║  ┃")
        print(f"┃ ⎥█⎪▌█▕▐⎪▍▎║█⎪▌                                                        ┇      {self.ticket_num:<10} ┃")
        print("╰━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╯")



#propertiessss!!!!
    @property
    def first_name(self):
        return self._first_name

    @first_name.setter
    def first_name(self, value):
        self._first_name = value

    @property
    def last_name(self):
        return self._last_name

    @last_name.setter
    def last_name(self, value):
        self._last_name = value

    @property
    def id(self):
        return self._id

    @id.setter
    def id(self, value):
        self._id = value

    @property
    def passport(self):
        return self._passport

    @passport.setter
    def passport(self, value):
        self._passport = value

    @property
    def ticket_num(self):
        return self._ticket_num

    @ticket_num.setter
    def ticket_num(self, value):
        self._ticket_num = value

    @property
    def business_class(self):
        return self._business_class

    @business_class.setter
    def business_class(self, value):
        self._business_class = value

    @property
    def destination(self):
        return self._destination

    @destination.setter
    def destination(self, value):
        self._destination = value

    @property
    def origin(self):
        return self._origin

    @origin.setter
    def origin(self, value):
        self._origin = value

    @property
    def seat_num(self):
        return self._seat_num

    @seat_num.setter
    def seat_num(self, value):
        self._seat_num = value

    @property
    def gate(self):
        return self._gate

    @gate.setter
    def gate(self, value):
        self._gate = value

    @property
    def flight_num(self):
        return self._flight_num

    @flight_num.setter
    def flight_num(self, value):
        self._flight_num = value

    @property
    def arrival_time(self):
        return self._arrival_time

    @arrival_time.setter
    def arrival_time(self, value):
        self._arrival_time = value

    @property
    def departure_time(self):
        return self._departure_time

    @departure_time.setter
    def departure_time(self, value):
        self._departure_time = value

    def __str__(self):
        return (f"Ticket #{self._ticket_num} - {self._first_name} {self._last_name} | "
                f"{'Business' if self._business_class else 'Economy'} Class | "
                f"{self._origin} -> {self._destination} | Seat: {self._seat_num} | "
                f"Gate: {self._gate} | Flight: {self._flight_num} | "
                f"Departs: {self._departure_time} | Arrives: {self._arrival_time}")
