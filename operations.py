from db import conn, cur

# cur.execute("DROP TABLE IF EXISTS students")

def create_table():

    create_script = '''
                CREATE TABLE IF NOT EXISTS students(
                    id SERIAL PRIMARY KEY,
                    name VARCHAR(50) NOT NULL,
                    age INT NOT NULL,
                    marks INT NOT NULL
                );
    '''
    cur.execute(create_script)

    conn.commit()

    print("Table created successfully!")

def add_student():
    try:
        name = input("Enter name: ")

        if not name.strip():
            print("Name cannot be empty!")
            return
        
        if not name.replace(" ","").isalpha():
            print("Name must contain only letters!")
            return
        
        age = int(input("Enter age: "))
        
        if not 1 <= age <= 120:
            print("Enter a valid age!")
            return
        
        marks = int(input("Enter the marks: "))
        
        if not 0 <= marks <= 100:
            print("Marks must be between 0 and 100!")
            return
        
        query = """
            INSERT INTO students(name,age,marks)
            VALUES(%s,%s,%s);
        """

        values = (name,age,marks)

        cur.execute(query, values)

        conn.commit()

        print("Student added successfully!")
    
    except ValueError:
        print("Age and marks must be numbers!")
    
    except Exception as e:
        print("ERROR: ",e)

def view_students():
    cur.execute("SELECT * FROM  students")

    students = cur.fetchall()

    for student in students:
        print(student)

def delete_student():

    view_students()
    try:
        student_id = int(input("Enter student ID to delete: "))

        delete_script = '''
            DELETE FROM students
            WHERE id = %s;
            '''
        
        values = (student_id,)

        cur.execute(delete_script,values)

        if cur.rowcount == 0:
            print("Student not found!")
        else:
            conn.commit()
            print("Student deleted successfully!")

    except ValueError:
        print("ID must be a number!")
        
    except Exception as e:
        print("ERROR: ",e)

def update_student():

    view_students()
    try:
        update_id = int(input("Enter the student ID to update: "))
        update_marks = int(input("Enter the new marks: "))

        update_query = '''
                UPDATE students
                SET marks = %s
                WHERE id = %s;
        '''

        values = (update_marks,update_id)

        cur.execute(update_query,values)

        if cur.rowcount == 0:
            print("Student not found!")
        else:
            conn.commit()
            print("Student marks updated successfully!")

    except ValueError:
        print("ID or Marks must be numbers!")
    except Exception as e:
        print("ERROR: ",e)

def search_student():

    try:

        search_name = input("Enter the student name to search: ")

        query = ''' 
            SELECT * FROM students
            WHERE LOWER(name) LIKE LOWER(%s)
        '''

        value = (f"%{search_name}%",)

        cur.execute(query, value)

        students = cur.fetchall()

        if not students:
            print("Student not found!")
        else:
            for student in students:
                print(student)
    
    except Exception as e:
        print("Error: ",e)


def Topper_finder():

    try:

        query = '''
            SELECT * FROM students
            WHERE marks=(
                SELECT MAX(marks)
                FROM students
            );
        '''
        cur.execute(query)

        toppers = cur.fetchall()

        if toppers:
            for topper in toppers:
                print(topper)
        else:
            print("No students found!")

    except Exception as e:
        print("Error: ",e)

def Students_statistics():

    try:

        cur.execute("SELECT COUNT(*) FROM students")
        total = cur.fetchone()

        cur.execute("SELECT AVG(marks) FROM students")
        avg = cur.fetchone()

        cur.execute("SELECT MAX(marks) FROM students")
        highest = cur.fetchone()

        cur.execute("SELECT MIN(marks) FROM students")
        lowest = cur.fetchone()

        print("\n========== Students Statistics ==========")
        print("Total Students --> ",total[0])
        print("Average Marks --> ",round(avg[0], 2))
        print("Highest Marks --> ",highest[0])
        print("Lowest Marks --> ",lowest[0])

    except Exception as e:
        print("Error: ",e)

def sort_students():
    try:
        print("\n1.Sort by name")
        print("2.Sort by marks")
        print("3.Sort by age")

        choice = input("Enter the choice to sort: ")

        if choice == '1':
            query = 'SELECT * FROM students ORDER BY name'
        
        elif choice == '2':
            query = 'SELECT * FROM students ORDER BY marks DESC'
        
        elif choice == '3':
            query = 'SELECT * FROM students ORDER BY age'

        else:
            print("Invalid choice!")
            return

        cur.execute(query)

        sorted_students = cur.fetchall()

        for student in sorted_students:
            print(student)
  
    except Exception as e:
        print("Error: ",e)

