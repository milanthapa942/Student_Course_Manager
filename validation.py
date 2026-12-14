import re

def validate_student(first_name, last_name, email):
    """Validate the basic information for a student."""
    if not first_name or not first_name.strip():
        raise ValueError("First name cannot be empty.")
    
    if not last_name or not last_name.strip():
        raise ValueError("Last name cannot be empty.")
    
    # Simple email regex check
    email_pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
    if not email or not re.match(email_pattern, email):
        raise ValueError("Please enter a valid email address.")
        
    return first_name.strip(), last_name.strip(), email.strip()

def validate_student_id(student_id):
    """Validate that a student ID is provided."""
    if not student_id:
        raise ValueError("Student ID is required.")
    
    # Ensure it's an integer (in case it comes from user input)
    try:
        return int(student_id)
    except (ValueError, TypeError):
        raise ValueError("Student ID must be a number.")