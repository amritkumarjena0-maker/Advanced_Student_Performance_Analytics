
# Advanced Student Performance Analytics

## Description
An advanced student performance management and analytics system developed using Python and MySQL. It stores student information, manages academic marks, and generates detailed performance reports.

## Features
- Add and manage student records
- Store student marks in MySQL
- Calculate total marks and percentages
- Automatic grade calculation
- Top 5 student ranking
- Class average analysis
- Subject-wise performance analysis
- Student performance reports
- Database integration

## Technologies
- Python 3.12
- MySQL 8.0
- MySQL Connector/Python
- SQL

## Requirements
- Python 3
- MySQL Server 8.0
- mysql-connector-python

## How to Run
1. Create the `student_analytics` database using `schema.sql`.
2. Configure MySQL credentials in `database.py`.
3. Run `main.py`.

## Algorithm
1. Start the application.
2. Establish a connection with MySQL.
3. Display the main menu.
4. Accept the user's choice.
5. Add or retrieve student records.
6. Store and retrieve academic marks.
7. Calculate percentages and grades.
8. Analyze class and subject performance.
9. Generate student rankings.
10. Display the results.
11. Repeat until the user selects Exit.
12. Stop the application.

## Flowchart

```text
          START
            |
            v
      Connect MySQL
            |
            v
       Display Menu
            |
            v
      Enter Choice
            |
            v
     Select Operation
            |
            v
     Process Student Data
            |
            v
     Perform Analytics
            |
            v
      Display Results
            |
            v
       Exit Selected?
         /       \
       No         Yes
       |           |
       v           v
   Main Menu      STOP
```

## Note
Ensure that MySQL Server is running and the database credentials are configured correctly before executing the application..
