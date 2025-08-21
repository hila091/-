import time

from net_bug import airport_utils
from net_bug.people.air_attendant import AirAttendant
from net_bug.people.client import Client
from net_bug.people.ground_attendant import GroundAttendant
from net_bug.people.security_guard import SecurityGuard

#תפריט של לקוחחחחחח
#הוא חייב לקבל את הדיילות ואת המאבטח כי ההוא צריך אותם כדי להיווצר/לעלות למטוס/לעבור אבטחה
def client_ui( ground_attendant: GroundAttendant,
          securityGuard: SecurityGuard, airAttendant: AirAttendant ):

    #קבלת פנים נעימה

    print("                    ✿  Welcome to Net Bug  ✿                      "
          " \n המקום שבו הטיסות תוקעות אותך רק בעננים לא בשרתים"
          " \n בנט באג אנו מבטיחים לטוס איתך עד הסוף כל עוד הטיסה לא קרסה באמצע"
          "\n וזהו חוויה נעימה וכולי וכלי"
          "\n נא להתנהג בהתאם!!!"
          )

    #הלקוח שלנו נעים להכיר נל
    client:Client= None
    while True:
        try:
            #קודם לבדוק אם הוא כבר קיים במערכת  אם לא הדיילת קרקע יוצרת אותו והוא קונה אצלה כרטיס
            #ואם כן הוא ישר עובר לתפריט שלו
            answer= input("Are you already signed in?")

            if answer in ("Y", "y", "yes", "Yes"):
                client_id= input("please enter your id: ")
                for c in airport_utils.AIRPORT.all_clients:
                    if c.id == client_id:
                        client= c
                        break
                if client:
                    break

            elif answer in ("N", "n", "No", "no", "q"):
                client: Client = ground_attendant.customer_service()
                break

            else:
                raise ValueError("This is a yes or no question, please try again")
        except ValueError as e:
            print(e)


    while True:
        print("------------------------------------------------------------------")
        print("                             ＭＥＮＵ                               ")
        print("------------------------------------------------------------------")
        print(" 1. View my flight ticket ⚯                                       ")
        print(" 2. To board a plane ✈                                            ")
        print(" 3. Go to duty free  $                                             ")
        print(" 4. What section am i?  ⌕                                          ")
        print(" q. Exit Our Air Port  ☞                                           ")

        choice= input()


        if choice == "1":
            client.plane_ticket.print_ticket()
        elif choice == "2":
            #אם הוא לא עבר את כל בדיקות האבטחה אז מעיפים אותו
            if not client.to_board_a_plane(securityGuard,airAttendant):
               print("I apologize for the inconvenience but you will not be able to board the flight\n"
                     "we will refund your money in a bit.\n"
                     "The system will get you out of here right now... sorry...☹ .")
               time.sleep(3)
               break

        elif choice == "3":
            #הוא יכול ללכת לדיוטי פרי ולקנות מהשהו
            client.go_to_duty_free()

        elif choice == "4":
            #הוא יכול לברר איפ ההוא נמצא אם הוא קצת אבוד ומרגיש לבד
            client.what_section_am_i(ground_attendant)

        elif choice == 'q':
            print("Goodbye! come back soon!")
            print("Exiting...☞")
            time.sleep(3)
            break
        else:
            print("Invalid choice. Please try again.")