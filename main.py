from operations import *

create_table()

while 1:

    print("\n1.Add students")
    print("2.View students")
    print("3.Update student")
    print("4.Delete student")
    print("5.Search Student")
    print("6.Find Topper")
    print("7.Students Statistics")
    print("8.sort_students")
    print("9.Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        add_student()

    elif choice == '2':
        view_students()

    elif choice == '3':
        update_student()
    
    elif choice == '4':
        delete_student()

    elif choice == '5':
        search_student()
    
    elif choice == '6':
        Topper_finder()

    elif choice == '7':
        Students_statistics()

    elif choice == '8':
        sort_students()
    
    elif choice == '9':
        break

    else:
        print("Invalid choice")

