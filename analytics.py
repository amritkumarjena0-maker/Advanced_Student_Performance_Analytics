from database import create_connection


def calculate_performance():

    connection = create_connection()

    if connection is None:
        return

    cursor = connection.cursor()

    query = """
        SELECT
            s.student_id,
            s.name,
            s.class_name,
            SUM(m.marks_obtained),
            SUM(m.total_marks),
            ROUND(
                SUM(m.marks_obtained) /
                SUM(m.total_marks) * 100, 2
            )
        FROM students s
        JOIN marks m
        ON s.student_id = m.student_id
        GROUP BY
            s.student_id,
            s.name,
            s.class_name
        ORDER BY 6 DESC
    """

    cursor.execute(query)

    results = cursor.fetchall()

    print("\n========== STUDENT PERFORMANCE REPORT ==========")

    for row in results:

        student_id, name, class_name, obtained, total, percentage = row

        if percentage >= 90:
            grade = "A+"
        elif percentage >= 80:
            grade = "A"
        elif percentage >= 70:
            grade = "B"
        elif percentage >= 60:
            grade = "C"
        elif percentage >= 40:
            grade = "D"
        else:
            grade = "F"

        print("----------------------------------------")
        print("Student ID:", student_id)
        print("Name:", name)
        print("Class:", class_name)
        print("Total Marks:", obtained, "/", total)
        print("Percentage:", percentage, "%")
        print("Grade:", grade)

    cursor.close()
    connection.close()


def class_average():

    connection = create_connection()

    if connection is None:
        return

    cursor = connection.cursor()

    query = """
        SELECT
            class_name,
            ROUND(AVG(student_percentage), 2)
        FROM (
            SELECT
                s.student_id,
                s.class_name,
                SUM(m.marks_obtained) /
                SUM(m.total_marks) * 100
                AS student_percentage
            FROM students s
            JOIN marks m
            ON s.student_id = m.student_id
            GROUP BY s.student_id, s.class_name
        ) AS performance
        GROUP BY class_name
    """

    cursor.execute(query)

    print("\n========== CLASS PERFORMANCE ==========")

    for row in cursor.fetchall():
        print("Class:", row[0])
        print("Average Percentage:", row[1], "%")

    cursor.close()
    connection.close()


def top_students():

    connection = create_connection()

    if connection is None:
        return

    cursor = connection.cursor()

    query = """
        SELECT
            s.name,
            ROUND(
                SUM(m.marks_obtained) /
                SUM(m.total_marks) * 100, 2
            ) AS percentage
        FROM students s
        JOIN marks m
        ON s.student_id = m.student_id
        GROUP BY s.student_id, s.name
        ORDER BY percentage DESC
        LIMIT 5
    """

    cursor.execute(query)

    print("\n========== TOP 5 STUDENTS ==========")

    for rank, row in enumerate(cursor.fetchall(), start=1):
        print(rank, row[0], "-", row[1], "%")

    cursor.close()
    connection.close()


def subject_analysis():

    connection = create_connection()

    if connection is None:
        return

    cursor = connection.cursor()

    query = """
        SELECT
            subject,
            ROUND(
                AVG(marks_obtained / total_marks * 100),
                2
            )
        FROM marks
        GROUP BY subject
        ORDER BY 2 DESC
    """

    cursor.execute(query)

    print("\n========== SUBJECT ANALYSIS ==========")

    for row in cursor.fetchall():
        print(row[0], ":", row[1], "%")

    cursor.close()
    connection.close()