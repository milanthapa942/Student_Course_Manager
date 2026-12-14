# Software Development – Week 2 Progress Report

**Group Members:**
1. Sobita Khadka
2. Milan Thapa

**Week:** Week 2  
**Topic:** Python and MySQL Database Operations

---

## 1. Introduction
During Week 2, we practised connecting Python with a MySQL database and performing basic database operations using Python. 

The main purpose was to understand how our application can communicate with the database, retrieve information, insert new records, and delete records.

## 2. Database Used
**Database name:** `student_manager`  
**Table used:** `students` (and `courses` for relationships)

### Student Table Structure
| Column | Data Type | Description |
|---|---|---|
| student_id | INT | Unique ID and primary key |
| first_name | VARCHAR(50) | Student's first name |
| middle_name | VARCHAR(50) | Optional middle name |
| last_name | VARCHAR(50) | Student's last name |
| email | VARCHAR(100) | Unique email |
| phone | VARCHAR(20) | Optional phone number |
| date_of_birth | DATE | Date of birth |

## 3. Tools and Technologies
- Python
- MySQL Database
- MySQL Connector for Python (`mysql-connector-python`)
- python-dotenv (for secure password management)
- Visual Studio Code
- MySQL Workbench

## 4. Connecting Python to MySQL
We established a connection using environment variables to keep passwords secure. We created a reusable `get_connection()` function inside `database.py`.

```python
import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password=os.environ.get("MYSQL_PASSWORD"), 
        database="student_manager"
    )
```


By using os.environ.get("MYSQL_PASSWORD"), the actual password is stored safely in a .env file and never appears in the source code.

## 5. Retrieving All Students (SELECT)

We used the fetchall() method to retrieve all records from the database. This is the exact function we later used for the "View Students" page in Streamlit.

python
def get_all_students():
    connection = get_connection()
    cursor = connection.cursor()
    
    try:
        cursor.execute("SELECT student_id, first_name, last_name, email FROM students")
        students = cursor.fetchall()
        return students
    finally:
        cursor.close()
        connection.close()
## 6. Inserting a New Student (INSERT)

We learned that we must use placeholders (%s) instead of formatting strings to prevent SQL injection. We also learned that connection.commit() is required to actually save the data permanently.

```python
def add_student(first_name, last_name, email):
    connection = get_connection()
    cursor = connection.cursor()
    
    try:
        sql = "INSERT INTO students (first_name, last_name, email) VALUES (%s, %s, %s)"
        cursor.execute(sql, (first_name, last_name, email))
        connection.commit()
        return True
    finally:
        cursor.close()
        connection.close()
```

## 7. Deleting a Student (DELETE)

We practised deleting records safely using the student_id as a parameter.

```python
def delete_student(student_id):
    connection = get_connection()
    cursor = connection.cursor()
    
    try:
        cursor.execute("DELETE FROM students WHERE student_id = %s", (student_id,))
        connection.commit()
        return True
    finally:
        cursor.close()
        connection.close()
```
## 8. Problems and Challenges

We encountered a TypeError while trying to read specific data from fetchone() because we forgot that it returns a tuple.
We had issues with the .env file not loading correctly, which caused "Access Denied" errors in MySQL. We fixed this by ensuring load_dotenv() was called before the connection was made.
We learned that we must always close the cursor and connection using the finally block, even if an error occurs.

## 9. Learning Outcomes

**By the end of Week 2, our group:**

Successfully connected a Python script to the live MySQL database.
Learned how to use SELECT, INSERT, and DELETE safely using placeholders (%s).
Understood the importance of commit() and resource management (cursor.close()).
Understood how to keep database passwords secure using a .env file.

## 10. Conclusion

Week 2 provided the foundational knowledge required to interact with a MySQL database using Python. We successfully practised creating reusable functions for connecting, reading, writing, and deleting data. These exercises formed the backbone of our student_operations.py module and gave us the confidence to begin building the interactive Streamlit interface in Week 3.