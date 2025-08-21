from getpass import getpass
from typing import Type

from net_bug import airport_utils
from net_bug.UI import client_menu, ground_attendant_menu, pilot_menu, shift_manager_menu, air_port_manager_menu
from net_bug.people.air_attendant import AirAttendant
from net_bug.people.air_port_manager import AirPortManager
from net_bug.people.ground_attendant import GroundAttendant
from net_bug.people.pilot import Pilot
from net_bug.people.security_guard import SecurityGuard
from net_bug.people.shift_manager import ShiftManager


def main_ui ():
    #תפריט שמוביל לכל התפריטים
    #מכל אחד מהאפוציות שואלים למספר עובד ואז מעבירים אותו לתפריט של אותו סוג עובד
    print("WELCOME TO NETBUG! \n")
    while True:
        print("\n------ SIGN IN AS: ------")
        print("1- Client")
        print("2- Ground Air Attendant")
        print("3- Pilot")
        print("4- Shift Manager")
        print("5- Airport Manager")
        print("q- Exit Our Air Port")

        choice = input("Choose an option: ")

        if choice == "1":
            #לקוח
            ground_attendant: GroundAttendant = next(
                (emp for emp in airport_utils.AIRPORT.all_staff if isinstance(emp, GroundAttendant) and emp.is_on_shift), None)
            air_attendant:AirAttendant= next((emp for emp in airport_utils.AIRPORT.all_staff if isinstance(emp, AirAttendant) and emp.is_on_shift), None)
            security_guard:SecurityGuard= next((emp for emp in airport_utils.AIRPORT.all_staff if isinstance(emp, SecurityGuard) and emp.is_on_shift), None)

            if not ground_attendant:
                print("there is no one available to receive you, either come back later or sign in as someone else")
                continue
            client_menu.client_ui(ground_attendant,security_guard,air_attendant)

        elif choice == "2":
            #דיילת קרקע
            while True:
                emp_id_input = input("Please enter your employee ID (or 'q' to quit): ").strip()

                if emp_id_input.lower() == 'q':
                    break

                if not emp_id_input.isdigit():
                    print("Invalid input. Please enter a numeric ID or 'q' to quit.")
                    continue

                emp_id = int(emp_id_input)
                ground_attendant: GroundAttendant = next((emp for emp in airport_utils.AIRPORT.all_staff
                                    if isinstance(emp, GroundAttendant) and emp.employee_num == emp_id),None)
                if ground_attendant:
                    ground_attendant_menu.ground_attendant_ui(ground_attendant)
                    break

                else:
                    print("No Ground Attendant found with that ID. Try again.")

        elif choice == "3":
            #טייס
            while True:
                emp_id_input = input("Please enter your employee ID (or 'q' to quit): ").strip()

                if emp_id_input.lower() == 'q':
                    break

                if not emp_id_input.isdigit():
                    print("Invalid input. Please enter a numeric ID or 'q' to quit.")
                    continue

                emp_id = int(emp_id_input)
                pilot: Pilot = next((emp for emp in airport_utils.AIRPORT.all_staff
                                if isinstance(emp,Pilot) and emp.employee_num == emp_id),None)

                if pilot:
                    pilot_menu.pilot_ui(pilot)
                    break
                else:
                    print("No Pilot found with that ID. Try again.")

        elif choice == "4":
            #מנהל משמרת
            while True:
                emp_id_input = input("Please enter your employee ID (or 'q' to quit): ").strip()

                if emp_id_input.lower() == 'q':
                    break

                if not emp_id_input.isdigit():
                    print("Invalid input. Please enter a numeric ID or 'q' to quit.")
                    continue

                emp_id = int(emp_id_input)
                shift_manager: ShiftManager = next((emp for emp in airport_utils.AIRPORT.all_staff
                                if isinstance(emp,ShiftManager) and emp.employee_num == emp_id),None)
                if shift_manager:
                    shift_manager_menu.shift_manager_ui(shift_manager)
                    break

                else:
                    print("No Shift manager found with that ID. Try again.")


        elif choice == "5":
            #מנהל כללי של שדה הצעופה
            while True:
                emp_id_input = input("Please enter your employee ID (or 'q' to quit): ").strip()

                if emp_id_input.lower() == 'q':
                    break

                if not emp_id_input.isdigit():
                    print("Invalid input. Please enter a numeric ID or 'q' to quit.")
                    continue
                emp_id = int(emp_id_input)
                air_port_manager: AirPortManager = next((emp for emp in airport_utils.AIRPORT.all_staff
                             if isinstance(emp, AirPortManager) and emp.employee_num == emp_id),None)
                if air_port_manager:
                    while True:
                        password= input("Please enter your special password: ")
                        if password.__eq__(air_port_manager.manager_password):
                            air_port_manager_menu.air_port_manager_ui(air_port_manager)
                            break
                        if password=='q':
                            break
                        else :
                            print("Incorrect password")

                else:
                    print("No Air Port Manager found with that ID. Try again.")

        elif choice == 'q':
            #יציאה מכל התוכנית בשלב הזה נשמרים כל הרשימות לקבצים כיף חיים
            print("Goodbye! come back soon!")
            print("Exiting...")
            airport_utils.AIRPORT.save_to_files()
            break
        else:
            print("Invalid choice. Please try again.")