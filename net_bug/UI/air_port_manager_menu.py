from net_bug import airport_utils
from net_bug.people.abstracts.employee import Employee
from net_bug.people.air_port_manager import AirPortManager
from net_bug.things.plane_ticket import PlaneTicket


def air_port_manager_ui(manager: AirPortManager):
    #תפריט של מנהל כלליייי
    #לו יש הכי הרבה דברים אבל כולם עבודים סמוך עליי לא צריך לבדוק
    #בכל אופציה שוב בודקים אם הוא נמצא במשמרת כדי שהוא יוכל לבצע את הפעולה
    while True:
        print("\n------AIR PORT MANAGER MENU------")
        print("1- Add Or Remove An Employee ")
        print("2- Add Item To Duty Free ")
        print("3- Change Flight Details")
        print("4- Change Client Or Employee Details")
        print("5- Show Flight Board")
        print("6- Show Flight Status")
        print("7- Show All Ticket Sold Today")
        print("8- Start Shift")
        print("9- End shift")
        print("q- Exit")

        choice = input("Choose an option: ")

        try:
            if choice == "1":
                if not manager.is_on_shift:
                    print("Sign on to your shift first!")
                    break
                #להוסיף או להוריד עובד
                print("\n--- Add/Remove Employee ---")
                #מיני תפריט
                while True:
                    try:
                        sub_choice = input("a - Add Employee\nb - Remove Employee\nq - Back\nChoice: ").lower()
                        if sub_choice == "a":
                            AirPortManager.create_employee()

                        elif sub_choice == "b":
                            emp_id =int( input("Enter the ID of the employee to remove: "))
                            if emp_id == 'q':
                                break

                            emp :Employee = next((e for e in airport_utils.AIRPORT.all_staff if e.id == emp_id), None)
                            if emp:
                                manager.remove_employee(emp)
                            else:
                                print(airport_utils.AIRPORT)
                                print("this employee doesn't exist, try again")

                        elif sub_choice == "q":
                            break

                        else:
                            print("Invalid choice. Please enter a, b, or q.")
                    except Exception as e:
                        print(f"Error: {e}")

            elif choice == "2":
                #להוסיף פריט לדיוטי
                if not manager.is_on_shift:
                    print("Sign on to your shift first!")
                    continue
                item_name = input("Enter duty-free item name: ")
                if item_name=='q':
                    continue
                price = float(input("Enter price: "))
                if price=='q':
                    continue

                manager.add_duty_free_item(item_name,price)
                print(f"{item_name} added successfully")

            elif choice == "3":
                if not manager.is_on_shift:
                    #לשנות את הפרטים בטיסה
                    print("Sign on to your shift first!")
                    continue
                while True:
                    try:
                        input_id = int(input("Enter flight ID to update: "))

                        if input_id == 'q':
                            continue

                        flight = next((f for f in airport_utils.AIRPORT.all_flights if f.flight_id == input_id), None)

                        if not flight:
                            print("Flight not found.")
                        else:
                           manager.change_flight_dets(flight)

                    except Exception as e:
                        print(f"Error: {e}")

            elif choice == "4":
                #לשנות פרטים של עובד או של לקוח
                if not manager.is_on_shift:
                    print("Sign on to your shift first!")
                    continue
                while True:
                    try:
                        person_type = input("Edit (c)lient or (e)mployee? ").lower()

                        if person_type == "c":
                            client_id = input("Enter client ID: ")
                            client = next((c for c in airport_utils.AIRPORT.all_clients if c.id == client_id), None)

                            if not client:
                                print("Client not found.")
                            else:
                                manager.change_client_dets(client)

                        elif person_type == "e":
                            emp_id = input("Enter employee ID: ")
                            emp = next((e for e in airport_utils.AIRPORT.all_staff if e.id == emp_id), None)
                            if not emp:
                                print("Employee not found.")
                            else:
                               manager.change_employee_dets(emp)

                        elif person_type=='q':
                            break

                        else:
                            print("Invalid option.")
                    except Exception as e:
                        print(f"Error: {e}")

            elif choice == "5":
                #הדפסה של לוח הטיסות
                if not manager.is_on_shift:
                    print("Sign on to your shift first!")
                    continue
                try:
                    airport_utils.AIRPORT.print_flight_schedule()
                except Exception as e:
                    print(f"Error: {e}")

            elif choice == "6":
                #בדיקת סטטוס של טיסה
                if not manager.is_on_shift:
                    print("Sign on to your shift first!")
                    continue
                try:
                    flight_id = input("Enter flight ID to check status: ")
                    manager.check_flight_status(flight_id)
                except Exception as e:
                    print(f"Error: {e}")


            elif choice == "7":
                #דוח כרטיסים
                #עובד רק כשיש כרטיסים מסתבר
                if not manager.is_on_shift:
                    print("Sign on to your shift first!")
                    continue
                try:
                    tickets :list[PlaneTicket]= airport_utils.AIRPORT.tickets
                    print(f"Tickets sold today: ")
                    for pt in tickets:
                        print(pt.print_ticket())
                except Exception as e:
                    print(f"Error: {e}")


            elif choice == "8":
                #התחלה משמשרת
                try:
                    if manager.is_on_shift:
                        print("Already signed on to shift")
                        continue
                    else :
                        manager.start_shift()
                    print("Shift started ")
                except Exception as e:
                    print(f"Error: {e}")

            elif choice == "9":
                #יציאה ממשמרת
                try:
                    if not manager.is_on_shift:
                        print("Sign on to your shift first!")
                        continue
                    manager.end_shift()
                    print("Shift ended ")
                except Exception as e:
                    print(f"Error: {e}")

            elif choice == "q":
                #יציאה
                print("Exiting manager menu.")
                break

            else:
                print("Invalid choice. Please select a number from the menu.")

        except Exception as e:
            print(f"An unexpected error occurred: {e}")