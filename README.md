# Student Management System

A simple **Student Management System** developed using Python and SQLite.  
This project allows an administrator to manage student records through a simple menu-based interface.

## Features

- 🔐 Admin Login
- ➕ Add Student
- 👀 View All Students
- 🔍 Search Student
- ✏️ Update Student Information
- 🗑️ Delete Student
- 📊 Total Student Count
- 💾 SQLite Database
- 🔄 Persistent Data Storage

## Technologies Used

- Python
- SQLite
- SQL
- Git
- GitHub

## Admin Login

**Username:** `admin`  
**Password:** `1234`

> For a real-world application, passwords should be securely hashed instead of being stored as plain text.

## Student Information

The system stores the following student details:

- Roll Number
- Student Name
- Department
- Semester

## Project Structure

```text
Student Management System/
│
├── Student_Management.py
├── README.md
├── .gitignore
└── student.db
```

## How to Run

### 1. Install Python

Make sure Python is installed on your computer.

### 2. Open the Project

Open the **Student Management System** folder in VS Code.

### 3. Run the Program

Open the VS Code terminal and run:

```bash
python Student_Management.py
```

### 4. Login

Enter the admin credentials:

```text
Username: admin
Password: 1234
```

After successful login, the Student Management System menu will appear.

## Database

This project uses **SQLite** to store student records.

The database file is created automatically when the program runs.

## CRUD Operations

The system supports all basic CRUD operations:

- **Create** – Add a new student
- **Read** – View and search student records
- **Update** – Modify student information
- **Delete** – Remove student records

## Future Improvements

- Graphical User Interface (GUI)
- Student photo upload
- Attendance management
- Marks/Result management
- Password hashing
- Admin registration
- Export student records to Excel/PDF

## Author

**Aparna**

Student Management System project developed for learning and portfolio purposes.