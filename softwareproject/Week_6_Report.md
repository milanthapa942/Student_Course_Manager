# Software Development – Week 6 Progress Report

**Group Members:**

1. Sobita Khadka
2. Milan Thapa


**Week:** Week 6  
**Topic:** Feature Completion, CRUD Operations, and Final Testing

## 1. Introduction

During Week 6, we completed the final core features of the Student Course Manager by adding the ability to Edit and Delete students. We also finalized our code structure and prepared the application for the final presentation.

## 2. Work Completed

Edit and Delete Functions: We added update_student and delete_student functions to student_operations.py, using safe SQL UPDATE and DELETE statements.
Manage Students UI: We created a "Manage Students" page in Streamlit with a dropdown to select a student. The form automatically fills with the student's current data, allowing the user to easily edit or delete them.
User Experience Improvements: We added a search bar to the "View Students" page so users can instantly filter by name or email. We also hid the database ID column and replaced it with a clean sequential row number.
Code Cleanup: We organized our project folders, ensured .gitignore was protecting our .env file, and finalized the README.md file with setup instructions.

## 3. Technologies and Tools

Technology / Tool	Purpose
Python	Backend programming
MySQL	Database management
Streamlit	User interface
Pandas	Displaying data tables
GitHub	Version control

## 4. Division of Team Responsibilities

[Sobita Khadka] – Database Management & Documentation: Ensured the DELETE queries wouldn't break foreign keys, updated the README, and prepared the final project screenshots.
[Milan Thapa] – Student Module and Backend: Implemented the update_student and delete_student functions, built the Streamlit forms for managing students, and fixed the sequential ID display bug.

## 5. Problems and Challenges

Auto-Increment Gaps: We noticed that when a student was deleted, the remaining students' IDs didn't renumber (e.g., 2, 3, 4 instead of 1, 2, 3). We solved this by keeping the database IDs intact but using Pandas to display a clean, sequential "No." column in the UI.
Date Formatting in Streamlit: Streamlit's st.date_input requires a Python date object. We had to use pd.to_datetime() to convert the MySQL string data before pre-filling the edit form.
## 6. Learning Outcomes

By the end of Week 6, our group:

Successfully implemented full CRUD (Create, Read, Update, Delete) functionality.
Learned how to use st.rerun() to update the interface immediately after a database change.
Improved the user interface with search features and clean data tables.

## 7. Conclusion

Week 6 marks the completion of the Student Course Manager application. The system now has a fully functional CRUD interface, robust validation, automated testing, and secure database connections. We are ready to submit the project and present our work.