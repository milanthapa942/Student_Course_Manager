# Software Development – Week 4 Progress Report

**Group Members:**

1. Sobita Khadka
2. Milan Thapa


**Week:** Week 4  
**Topic:** Reliable Applications (Validation, Exceptions, Transactions)

## 1. Introduction

During Week 4, our focus shifted to making the application reliable. Following the lecture guidelines, we learned how to validate inputs, handle database errors gracefully, and protect our data using transactions.

## 2. Work Completed

Input Validation (validation.py): We separated our validation rules into a reusable file. The app now checks for empty names, improper spaces, and invalid email formats before interacting with the database.
Separating Errors: We updated our app.py to handle ValueError (user mistakes) by showing a red st.error() message, while hiding technical mysql.connector.Error messages from the user.
Data Protection: We implemented connection.commit() to save data safely and connection.rollback() in our student_operations.py to ensure that if an insert fails halfway through, no partial data is saved.
Resource Management: We ensured that database cursors and connections are always closed using the finally: block.

## 3. Technologies and Tools

Technology / Tool	Purpose
Python	Backend programming
MySQL	Database management
Streamlit	User interface
python-dotenv	Secure password management

## 4. Division of Team Responsibilities

[Sobita Khadka] – Database Management: Ensured that MySQL constraints and relationships were correct. Helped map the transaction handling logic.
[Milan Thapa] – Student Module and Backend: Developed the validation.py rules, updated the backend functions with commit() and rollback(), and enhanced the Streamlit error messages.

## 5. Problems and Challenges

Empty Strings in MySQL: We learned that MySQL's NOT NULL constraint does not stop an empty string (""). We resolved this by using .strip() in our validate_student function to reject names with only spaces.
Database Connection Errors: We faced an Access Denied error because our .env file wasn't being read. We resolved this by aligning our environment variable names (MYSQL_PASSWORD) with the lecture slides.

## 6. Learning Outcomes

By the end of Week 4, our group:

Understood how to separate application logic from the user interface.
Learned how to use try, except, and finally to close connections properly.
Implemented robust validation to protect the database from bad data.

## 7. Conclusion

Week 4 made our application much safer. By adding strict validation and transaction handling, we can now guarantee that the user will see friendly error messages, and the database will never be left in a broken or half-updated state.