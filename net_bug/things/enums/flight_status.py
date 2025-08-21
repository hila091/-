from enum import Enum

#כל המודים שיכולים להיות לטיסה
class FlightStatus(Enum):
    ON_TIME = "On Time"
    DELAYED = "Delayed"
    CANCELLED = "Cancelled"
    SCHEDULED = "Scheduled"
    DEPARTED = "Departed"
    ARRIVED = "Arrived"
    DIVERTED = "Diverted"
    BOARDING = "Boarding"