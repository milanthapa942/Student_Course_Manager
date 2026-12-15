# Software Development – Week 3 Progress Report

**Group Members:**

1. Sobita Khadka
2. Milan Thapa



**Week:** Week 3  
**Topic:** Database Integration, Interactive Streamlit UI, and Modular Programming

## 1. Introduction

During Week 3, our group moved from basic database practice to building a fully interactive web application. The main goal was to integrate Python with MySQL using modular programming and create a user-friendly interface using Streamlit.

## 2. Project Overview

We successfully implemented the core structure of the Student Course Manager. The application now allows users to view all students in a clean data table and add new students using a web form.

## 3. Work Completed

Modular Programming: We organized our code into separate layers: database.py for connections, validation.py for rules, student_operations.py for SQL queries, and app.py for the Streamlit UI.
Streamlit Forms: We used st.form to ensure that database inserts only happen when the user explicitly clicks the "Save Student" button, preventing accidental data duplication during Streamlit reruns.
SQL Placeholders: We used %s placeholders for all SQL queries to protect against SQL injection.
Data Display: We used pandas to convert database records into a clean, readable DataFrame on the screen.

## 4. Technologies and Tools

Technology / Tool	Purpose
Python	Backend programming
MySQL	Database management
Streamlit	User interface
Pandas	Displaying data tables
mysql-connector-python	Connecting Python with MySQL
GitHub	Code sharing and version control

## 5. Division of Team Responsibilities

[Sobita Khadka] – Database Management & Documentation: Maintained the MySQL database, ensured the student_manager schema was created correctly, and documented the progress.

[Milan Thapa] – Student Module and Backend: Developed the Python logic, wrote the SQL queries for inserting and retrieving students, and built the Streamlit UI forms.

## 6. Problems and Challenges

Streamlit Reruns: We learned that Streamlit reruns the script from top to bottom on every interaction. We solved this by using st.form and st.form_submit_button.
File Path Errors: We faced issues with the .env file not being found. We resolved this by ensuring load_dotenv() was placed correctly in database.py.
Git Ignore: We ensured that our .env file was added to .gitignore so our MySQL passwords were not uploaded to GitHub.

## 7. Learning Outcomes

By the end of Week 3, our group:

Successfully built a multi-page Streamlit interface.
Understood how to handle user input safely using forms and placeholders.
Learned how to display MySQL data in a web browser using Pandas DataFrames.
Implemented a fully working "Add" and "View" feature.

## 8. Conclusion

Week 3 was highly productive. We successfully built the bridge between our Python logic, the MySQL database, and the Streamlit frontend. We now have a working application that can securely store and display student data.
