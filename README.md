# Employee Database Management System

A Python command-line application for managing employee records using MySQL database. Built as a learning project to practice database operations and Python programming.

## Features

- **View All Records**: Display complete employee database
- **Search Employee**: Find specific employee by employee number
- **Salary Queries**: 
  - Filter employees by minimum salary
  - Search within salary ranges
  - Combined salary and department filters
- **Add Records**: Insert new employee information
- **Update Records**: Modify existing employee details
- **Delete Records**: Remove employee entries
- **Interactive Menu**: User-friendly command-line interface

## Technologies Used

- **Python 3**
- **MySQL** 
- **mysql-connector-python** library

## Database Schema

The system manages an `employee` table with the following fields:
- `empno` - Employee Number
- `ename` - Employee Name
- `job` - Job Title
- `salary` - Salary
- `doj` - Date of Joining
- `deptno` - Department Number

## Setup Instructions

1. Install MySQL on your system
2. Install Python MySQL connector:
```bash
   pip install mysql-connector-python
```
3. Create a database named `emp` in MySQL
4. Create the employee table with appropriate schema
5. Update database credentials in the script (host, user, password)
6. Run the program:
```bash
   python employee_management.py
```

## Usage

Run the script and choose from the menu options (1-9) to perform various database operations. The program will guide you through each operation with prompts.

## Note

This is an educational project. The code uses basic string formatting for SQL queries. For production use, parameterized queries should be implemented to prevent SQL injection.
