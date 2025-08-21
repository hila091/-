from net_bug import airport_utils
from net_bug.people.shift_manager import ShiftManager


def shift_manager_ui( manager: ShiftManager):
    #הצפריט של מנהל משמרת
    #הכל מוקף בלולאות WHILE כי כל עוד הנר דולק אפשר לתקן
    while True:
        print("\n------SHIFT MANAGER MENU------")
        print("1- Start Shift ")
        print("2- End Shift ")
        print("3- Add Employee To Section List ")
        print("4- Remove Employee From Section List ")
        print("5- Create A Flight")
        print("q- Exit")

        choice = input("Choose an option: ")

        #בודק לפי כל אופציה אם הוא כבר נמצא במשמרת ואם כן הוא לא נותן לו להםעיל את הפעולה
        if choice == "1":
            #להיכנס למשמרת
            if manager.is_on_shift:
                print("Shift already started")
                continue
            manager.start_shift()

        elif choice == "2":
            #לצאת ממשמרת
            if not manager.is_on_shift:
                print("Sign on to your shift first!")
                break
            print("your shift ended")
            manager.end_shift()

        elif choice == "3":
            #להוסיך עובד לרשימה של עובדים בטרמינל
            if not manager.is_on_shift:
                print("Sign on to your shift first!")
                continue
            manager.add_to_list()

        elif choice == "4":
            #להוריד עובד מהרשימה
            if not manager.is_on_shift:
                print("Sign on to your shift first!")
                continue
            manager.remove_from_list()

        elif choice == "5":
            #ליצור טיסהההה
            if not manager.is_on_shift:
                print("Sign on to your shift first!")
                continue
            ShiftManager.create_a_flight(airport_utils.AIRPORT.all_flights)

#תמיד נונתים אוםציה ליצאיה מהתםריט הנוכחי וללכת אחורה
        elif choice == 'q':
            break
        else:
            print("Invalid choice. Please try again.")