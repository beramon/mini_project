# Student Management System

A desktop application that helps educational institutions manage student information in one place.
Built with **Python (Tkinter)** for the interface and **MySQL** for data storage.

## Problem
Student information is often stored in different files or on paper, so finding and updating
records takes a lot of time. This system keeps all student records in one database.

## Features (CRUD)
- **Create** – add new students
- **Read** – view all registered students and search by name, email or major
- **Update** – change a student's name, email, major or year level
- **Delete** – remove student records that are no longer needed

## How it works
1. The user enters information in the application interface.
2. Python processes the input and sends SQL commands to MySQL.
3. MySQL stores the data and returns the results to the application.

## Database design
Table: **Students**

| Column     | Type         | Description                          |
|------------|--------------|--------------------------------------|
| student_id | INT          | Primary key, auto increment          |
| full_name  | VARCHAR(100) | Student's full name                  |
| email      | VARCHAR(100) | Unique email address                 |
| major      | VARCHAR(100) | Study program                        |
| year_level | INT          | Year of study (1–4)                  |

## Project structure
```
student-management-system/
├── main.py           # Tkinter interface (form, buttons, student list)
├── db.py             # MySQL connection and CRUD functions
├── database.sql      # Creates the database, table and sample data
├── requirements.txt  # Python libraries
├── .env.example      # Database settings template
└── .gitignore
```

## Installation
1. Install **Python 3.8+** and **MySQL Server**.
2. Install the libraries:
   ```bash
   pip install -r requirements.txt
   ```
3. Create the database (or open `database.sql` in MySQL Workbench and run it):
   ```bash
   mysql -u root -p < database.sql
   ```
4. Copy `.env.example` to a new file named `.env` and write your MySQL password in it.
5. Run the application:
   ```bash
   python main.py
   ```

## Usage
- Fill in the form on the left and click **Add** to save a new student.
- Click a student in the list on the right to load their data into the form.
- Change the fields and click **Update**, or click **Delete** to remove the student.
- Use **Search** to find students, and **Show All** to see the full list again.

## Future improvements
- Attendance management
- Grade management

## Team
| Member | Role |
|--------|------|
| Student 1 | Introduction and problem |
| Student 2 | Main features (CRUD) |
| Student 3 | System and database design |
| Student 4 | Application interface |
| Student 5 | Implementation, testing and demo |
