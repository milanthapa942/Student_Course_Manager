from database import get_connection
from validation import validate_student, validate_student_id

def get_all_students():
    """Fetch all students from the database."""
    connection = get_connection()
    cursor = connection.cursor()
    
    try:
        cursor.execute(
            "SELECT student_id, first_name, last_name, email, date_of_birth FROM students ORDER BY student_id"
        )
        return cursor.fetchall()
    finally:
        cursor.close()
        connection.close()

def add_student(first_name, last_name, email, dob, phone=None):
    """Add a new student to the database."""
    first_name, last_name, email = validate_student(first_name, last_name, email)
    
    connection = get_connection()
    cursor = connection.cursor()
    
    try:
        # Check if email already exists
        cursor.execute("SELECT student_id FROM students WHERE email = %s", (email,))
        if cursor.fetchone():
            raise ValueError(f"A student with the email '{email}' already exists.")

        # Insert student
        sql = """
            INSERT INTO students (first_name, last_name, email, date_of_birth, phone) 
            VALUES (%s, %s, %s, %s, %s)
        """
        cursor.execute(sql, (first_name, last_name, email, dob, phone))
        connection.commit()
        return True
        
    except Exception:
        connection.rollback()
        raise
    finally:
        cursor.close()
        connection.close()

def update_student(student_id, first_name, last_name, email, dob, phone=None):
    """Update an existing student in the database."""
    validate_student_id(student_id)
    first_name, last_name, email = validate_student(first_name, last_name, email)
    
    connection = get_connection()
    cursor = connection.cursor()
    
    try:
        # Check if another student already has this email
        cursor.execute("SELECT student_id FROM students WHERE email = %s AND student_id != %s", (email, student_id))
        if cursor.fetchone():
            raise ValueError(f"Another student is already using the email '{email}'.")

        # Update the student
        sql = """
            UPDATE students 
            SET first_name = %s, last_name = %s, email = %s, date_of_birth = %s, phone = %s
            WHERE student_id = %s
        """
        cursor.execute(sql, (first_name, last_name, email, dob, phone, student_id))
        connection.commit()
        return True
        
    except Exception:
        connection.rollback()
        raise
    finally:
        cursor.close()
        connection.close()

def delete_student(student_id):
    """Delete a student from the database."""
    validate_student_id(student_id)
    
    connection = get_connection()
    cursor = connection.cursor()
    
    try:
        cursor.execute("DELETE FROM students WHERE student_id = %s", (student_id,))
        connection.commit()
        return True
    except Exception:
        connection.rollback()
        raise
    finally:
        cursor.close()
        connection.close()