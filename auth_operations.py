from database import get_connection

def check_login(email, password):
    """Return True if email and password match a row in the admins table."""
    connection = get_connection()
    cursor = connection.cursor()
    try:
        cursor.execute(
            "SELECT admin_id FROM admins WHERE email = %s AND password = %s",
            (email, password)
        )
        return cursor.fetchone() is not None
    finally:
        cursor.close()
        connection.close()