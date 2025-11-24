from db.connection import get_connection
from db.load_csv import Load_CSV_into_DB
from db.queries import search_by_institution, search_by_course, get_most_common_course, get_course_count_per_district, run_free_query


def print_menu():
    print("""    
    1. Load CSV into DB
    2. Search records by institution name
    3. Search records by course name
    4. Find most/least common course
    5. Show course count per district
    6. Free SQL query
    7. Exit
                               
""")
    

if __name__ == "__main__":
    while True:
        try:
            print_menu()
            choice = int(input())
            match choice:
                case 1:
                    Load_CSV_into_DB(get_connection())
                case 2:
                    print(search_by_institution(get_connection(), input("input keyword: ")))
                case 3:
                    print(search_by_course(get_connection(), input("input keyword: ")))
                case 4:
                    print(get_most_common_course(get_connection()))
                case 5:
                    print(get_course_count_per_district(get_connection()))
                case 6:
                    print(run_free_query(get_connection(), input("input SELECT queiry: ")))
                case 7:
                    break
        except:
            print("worng number or queriy - try agine")

        




