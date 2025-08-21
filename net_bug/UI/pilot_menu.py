from net_bug.people.pilot import Pilot

#from shir
def pilot_ui(pilot: Pilot):
    #תפריט של טייס
    while True:
        print("\n------PILOT MENU------")
        print("1- Start Flight")
        print("2- End Flight")
        print("3- Announce Emergency")
        print("4- Show Plane Details")
        print("5- Show Flight Details")
        print("6- Start Shift")
        print("7- End shift")
        print("q- Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            #להתחיל משמרת
            if not pilot.is_on_shift:
                print("Sign on to shift first!")
                continue
            pilot.start_flight()

        elif choice == "2":
            #לסיים משמרת

            if not pilot.is_on_shift:
                print("Sign on to shift first!")
                continue
            pilot.end_flight()

        elif choice == "3":
            #להודיע כשיש מקרה חירום בטיסה
            if not pilot.is_on_shift:
                print("Sign on to shift first!")
                continue
            pilot.announcement_emergency()

        elif choice == "4":
            #לראות את כל הפרטים של המטוס
            if not pilot.is_on_shift:
                print("Sign on to shift first!")
                continue
            pilot.show_plane_details()

        elif choice == "5":
            #לראות את כל הפרטים של טיסה
            if not pilot.is_on_shift:
                print("Sign on to shift first!")
                continue
            pilot.show_flight_details()

        elif choice == "6":
            #להתחיל ממשמרת
            if pilot.is_on_shift:
                print("Already on shift")
                continue
            pilot.start_shift()

        elif choice == "7":
            #לצאת ממשרמת
            if not pilot.is_on_shift:
                print("Sign on to shift first!")
                continue
            pilot.end_shift()
        #bye bye
        elif choice == 'q':
            break
        else:
            print("Invalid choice. Please try again.")