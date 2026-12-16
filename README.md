# Student Course Manager

## Project Overview
The Student Course Manager is a Python-based web application designed to help university administrators manage student records. It features a secure Streamlit interface that connects to a MySQL database, allowing users to view, add, edit, search, and delete student information.

## Application Screenshots

### 1. Streamlit User Interface
Here is the main dashboard where administrators can view, search, and manage student records.
![Streamlit App](ApplicationScreenshots/streamlit%20run%20app.py.png)


### 2. MySQL Database Verification
Proof of the database schema and successfully inserted records in MySQL Workbench.
![MySQL Workbench](ApplicationScreenshots/mysql_workbench_query.png)

### 3. Automated Testing (Pytest)
All automated validation and integration tests pass successfully.
![Pytest Results](ApplicationScreenshots/pytest_passed.png)


## Main Features
- **View Students:** Display all students in a clean data table with a built-in search bar.
- **Add Student:** A validated form to insert new students into the database.
- **Manage Students:** Select a student from a dropdown to edit their details or delete them.
- **Data Validation:** Prevents empty names and invalid emails from reaching the database.
- **Automated Testing:** Includes pytest unit tests and integration tests to ensure code reliability.

## Technologies Used
- **Python** (Application logic)
- **Streamlit** (Frontend User Interface)
- **MySQL** (Database Management)
- **Pandas** (Data formatting)
- **Pytest** (Automated Testing)
- **python-dotenv** (Secure credential management)


## Admin Login
- **Email:** `miilanthaapa@gmail.com`
- **Password:** `Milan123`

## Project Structure
```text
Student_Course_Manager/
│
├── app.py                  # Streamlit UI
├── database.py             # MySQL connection setup
├── validation.py           # Input validation logic
├── student_operations.py   # SQL CRUD operations
├── requirements.txt        # Dependencies
├── pytest.ini              # Pytest configuration
├── student_manager_db.sql  # Database schema and sample data
│
└── tests/
    ├── test_validation.py      # Unit tests
    └── test_integration_db.py  # Database integration tests
    
    
