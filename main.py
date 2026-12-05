from database import create_connection
from analytics import (
    calculate_performance,
    class_average,
    top_students,
    subject_analysis
)

def add_student():

    connection = create_connection()

    if connection is None:
        return

    cursor = connection.cursor()

    print("\n========== ADD STUDENT ==========")

    name = input("Enter student name: ")
    age = int(input("Enter age: "))
    gender = input("Enter gender: ")
    class_name = input("Enter class: ")

    query = """
        INSERT INTO students
        (name, age, gender, class_name)
        VALUES (%s, %s, %s, %s)
    """

    cursor.execute(query, (name, age, gender, class_name))

    connection.commit()

    print("Student added successfully!")
    print("Student ID:", cursor.lastrowid)

    cursor.close()
    connection.close()

def add_marks():

    connection = create_connection()

    if connection is None:
        return

    cursor = connection.cursor()

    print("\n========== ADD STUDENT MARKS ==========")

    student_id = int(input("Enter student ID: "))
    subject = input("Enter subject: ")
    obtained = float(input("Enter obtained marks: "))
    total = float(input("Enter total marks: "))

    if total <= 0 or obtained < 0 or obtained > total:
        print("Invalid marks.")
    else:
        query = """
            INSERT INTO marks
            (student_id, subject, marks_obtained, total_marks)
            VALUES (%s, %s, %s, %s)
        """

        try:
            cursor.execute(
                query,
                (student_id, subject, obtained, total)
            )

            connection.commit()
            print("Marks added successfully!")

        except Exception as e:
            connection.rollback()
            print("Error:", e)

    cursor.close()
    connection.close()

def display_students():

    connection = create_connection()

    if connection is None:
        return

    cursor = connection.cursor()

    cursor.execute("""
        SELECT student_id, name, age, gender, class_name
        FROM students
        ORDER BY student_id
    """)

    print("\n========== STUDENT RECORDS ==========")

    for row in cursor.fetchall():
        print(row)

    cursor.close()
    connection.close()

def main():

    while True:

        print("\n")
        print("=" * 50)
        print("       STUDENT PERFORMANCE ANALYTICS")
        print("=" * 50)

        print("1. Add Student")
        print("2. Add Student Marks")
        print("3. Display Students")
        print("4. Student Performance Report")
        print("5. Class Average Analysis")
        print("6. Top 5 Students")
        print("7. Subject-wise Analysis")
        print("8. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_student()

        elif choice == "2":
            add_marks()

        elif choice == "3":
            display_students()

        elif choice == "4":
            calculate_performance()

        elif choice == "5":
            class_average()

        elif choice == "6":
            top_students()

        elif choice == "7":
            subject_analysis()

        elif choice == "8":
            print("Thank you for using Student Analytics!")
            break

        else:
            print("Invalid choice! Try again.")

if __name__ == "__main__":
    main()