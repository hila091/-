import traceback

from net_bug.airport_utils import start, AIRPORT


#נקודת ההתחלה של התכנית, פה מופעלת פונקצית הSTART
# ובמקרה שמופעלת שגיאה וקורס התכנית שומר את כל הקבצים עם FINALLY
def main():
    try:
        start()
    except Exception as e:
        print(f"booyaa {e} ")
        traceback.print_exc()

    finally:
       AIRPORT.save_to_files()

if __name__=="__main__":
    main()