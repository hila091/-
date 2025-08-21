import re
from abc import ABC, abstractmethod

#מחלקת אדם
#ממש כמו אדם מאדם וחווה הוא אבן הבנייה של כולם אם הולכין אחרוה מספיק מגיעים אליו
class Person (ABC):
    def __init__(self, id: int, first_name: str, last_name: str, age: int, phone_num: str):
        self._id = id
        self._first_name = first_name
        self._last_name = last_name
        self._age = age
        self._phone_num = phone_num

#זה ההפיכה למילון של האובייקט וזה האחד שכולם קוראים לו ומוסיפים עליו את הנתונים שלהם
    def to_dict(self):
        return {
            "id": self._id,
            "first_name": self._first_name,
            "last_name": self._last_name,
            "age": self._age,
            "phone_num": self._phone_num,
        }

#את זה חייב שיהיה לכולם אבל צריך שכל אחד יבנה את זה בצורה שונה
    @classmethod
    def from_dict(cls, data):
        # Since Person is abstract, this should be implemented by subclasses
        pass

#properitess!!!!!
    #עם רגקס
    @property
    def id(self):
        return self._id

    @id.setter
    def id(self, value):
        if value < 0:
            raise ValueError("ID cannot be negative")
        self._id = value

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
    def age(self):
        return self._age

    @age.setter
    def age(self, value):
        if value < 0:
            raise ValueError("Age cannot be negative")
        self._age = value

    @property
    def phone_num(self):
        return self._phone_num

    @phone_num.setter
    def phone_num(self, value):
        if not re.match(r'^(\+?\d{9,15})$', value):
            raise ValueError("Invalid phone number format. Must be 9-15 digits, optional + at start.")
        self._phone_num = value


    def __str__(self):
        return f"{self.first_name} {self.last_name}, Age: {self.age}, Phone: {self.phone_num}, ID: {self.id}"