from net_bug.people.ground_attendant import GroundAttendant


def ground_attendant_ui(attendant:GroundAttendant):
    #תפריט של דיילת קרקעעעע
    while True:
        print("\n------GROUND ATTENDANT MENU------")
        print("1- Start Shift")
        print("q- Exit")

        choice = input("Choose an option: ")
        if choice == "1":
           attendant.start_shift()
           break
        elif choice == "q":
            return
        else:
            print("Invalid choice. Please try again.")
#אחרי שוידאנו שהיא נמצאית במשמרת היא יכולה לראות את האופציות שיש לה
    #ובכללי זהו זה די פשוט בכל אופציה מועברים לפונקציה הזאת במחלקה שלה
    while True:
        print("\n------GROUND ATTENDANT MENU------")
        print("1- Flight Status Update")
        print("2- View Flight Schedule")
        print("3- End Shift")
        print("q- Exit")

        choice = input("Choose an option: ")

        if choice == "1":
           attendant.flight_status_update()
        elif choice == "2":
           attendant.view_flight_schedule()
        elif choice == "3":
            attendant.end_shift()
        elif choice == 'q':
            break
        else:
            print("Invalid choice. Please try again.")