# 📊 Daily Progress – Student Course Manager

> **Project:** Student Course Manager  
> **Team Members:** Milan Thapa, Sobita Khadka  
> **Purpose:** To record weekly progress, completed activities, challenges and upcoming tasks.

---

# 📅 Week 1 – Project Introduction and Planning

## 👨‍💻 Sobita Khadka – Database Management & Documentation
**✅ Work Completed**
- Reviewed the requirements for the Student Course Manager system.
- Discussed the database structure (students, courses, enrollments).
- Created the GitHub repository and organised project documentation.
- Discussed testing strategies (validations, UI testing).

**⚠️ Problems Faced**
- Needed to decide how to handle course assignments (One-to-Many relationships).
- Organising team workflows and setting up the README.

**🎯 Next Steps**
- Prepare the `schema.sql` and ensure the MySQL database is ready.
- Set up the `.env` file guidelines.

## 👨‍💻 Milan Thapa – Student Module and Backend
**✅ Work Completed**
- Reviewed the requirements for student management (Add, View, Edit, Delete).
- Discussed validation rules (email format, date of birth).
- Reviewed how courses relate to students and planned SQL JOIN queries.
- Participated in planning the Python backend and Streamlit interface.

**⚠️ Problems Faced**
- Needed to understand how Streamlit forms would handle date inputs.
- Handling `None` values for `course_id` if a student is not assigned to a course.

**🎯 Next Steps**
- Practise Python–MySQL connection and prepare for Student CRUD development.

---

# 📅 Week 2 – Python and MySQL Database Operations

## 👨‍💻 Sobita Khadka – Database Management & Documentation
**✅ Work Completed**
- Created the `student_manager` database and `students` table in MySQL.
- Documented the database schema for the team.

**⚠️ Problems Faced**
- Ensuring the foreign key constraints (`ON DELETE SET NULL`) were correct.

**🎯 Next Steps**
- Support the Python-MySQL connection integration.

## 👨‍💻 Milan Thapa – Student Module and Backend
**✅ Work Completed**
- Connected Python to MySQL using `mysql-connector-python` and `python-dotenv`.
- Practised `SELECT`, `INSERT`, and `DELETE` queries in Python.
- Planned the validation logic for emails and names.

**⚠️ Problems Faced**
- Encountered a `TypeError` while handling `fetchone()` results.
- Fixing `.env` file path issues to load the password securely.

**🎯 Next Steps**
- Develop modular files (`database.py`, `validation.py`, `student_operations.py`).

---

### 📌 Week 2 – Team Summary
- Reviewed the existing MySQL database and tables.
- Practised basic Python–MySQL operations (CRUD).
- Improved understanding of retrieving, inserting and deleting database records.
- Prepared for the next stage: building the Streamlit UI.

---

# 📅 Week 3 – Database Integration & UI Development

## 👨‍💻 Sobita Khadka – Database Management & Documentation
**✅ Work Completed**
- Verified that the MySQL database schema matched the application requirements.
- Updated the project documentation and README to include setup instructions.
- Checked that `.env` was protected by `.gitignore` so passwords were not pushed to GitHub.

**⚠️ Problems Faced**
- Making sure the README explained how to recreate the database correctly for the teacher.

**🎯 Next Steps**
- Begin writing automated tests for the validation logic.

## 👨‍💻 Milan Thapa – Student Module and Backend
**✅ Work Completed**
- Built the modular Python structure (`database.py`, `student_operations.py`, `app.py`).
- Created the Streamlit interface with a sidebar menu ("View Students" and "Add Student").
- Implemented the `st.form` to ensure database inserts only happen when the user clicks "Save".
- Used SQL placeholders (`%s`) to protect against SQL injection.

**⚠️ Problems Faced**
- Learning how Streamlit reruns the script on every interaction.
- Fixing `.env` file issues that caused "Access Denied" errors in MySQL.

**🎯 Next Steps**
- Add validation (`validation.py`) and error handling for database transactions.

---

### 📌 Week 3 – Team Summary
- Successfully connected the Streamlit frontend to the MySQL database.
- Built the "View Students" and "Add Student" features.
- Implemented secure database connections using `python-dotenv`.
- Displayed data cleanly using Pandas DataFrames.

---

# 📅 Week 4 – Reliable Applications (Validation & Transactions)

## 👨‍💻 Sobita Khadka – Database Management & Documentation
**✅ Work Completed**
- Reviewed the database transaction logic to ensure data consistency.
- Documented the difference between `ValueError` (user error) and `mysql.connector.Error` (database error).

**⚠️ Problems Faced**
- Understanding how `rollback()` prevents half-saved data.

**🎯 Next Steps**
- Prepare test cases for the validation logic.

## 👨‍💻 Milan Thapa – Student Module and Backend
**✅ Work Completed**
- Created `validation.py` to check for empty names, spaces, and invalid emails.
- Implemented `connection.commit()` and `connection.rollback()` in `student_operations.py`.
- Updated `app.py` with a `safe_call` function to show friendly error messages to the user.

**⚠️ Problems Faced**
- MySQL's `NOT NULL` constraint did not stop empty strings (`""`), so we had to use `.strip()` in Python.

**🎯 Next Steps**
- Write automated tests using `pytest`.

---

### 📌 Week 4 – Team Summary
- Added robust validation to prevent bad data from reaching the database.
- Implemented transaction handling (`commit` and `rollback`) for data safety.
- Improved the user experience by catching and displaying errors clearly.

---

# 📅 Week 5 – Finding and Preventing Bugs (Pytest)

## 👨‍💻 Sobita Khadka – Database Management & Documentation
**✅ Work Completed**
- Wrote `test_integration_db.py` to test the live MySQL database connection.
- Documented the pytest results and updated the README with testing instructions.

**⚠️ Problems Faced**
- Fixing Python import errors when moving test files into a `tests` folder.

**🎯 Next Steps**
- Support final feature completion and UI improvements.

## 👨‍💻 Milan Thapa – Student Module and Backend
**✅ Work Completed**
- Installed `pytest` and wrote unit tests in `test_validation.py`.
- Wrote tests to check edge cases: empty names, invalid emails, and missing IDs.
- Fixed a bug where the test expected "Invalid email" but the code returned "Please enter a valid email address."

**⚠️ Problems Faced**
- Running `python -m pytest` failed on Mac, so we had to use `python3 -m pytest -v`.

**🎯 Next Steps**
- Build the Edit and Delete features.

---

### 📌 Week 5 – Team Summary
- Successfully created a full automated test suite using `pytest`.
- Achieved 14 passing tests, proving the validation and database logic are reliable.
- Learned how to use `assert` statements and `pytest.raises()`.

---

# 📅 Week 6 – Feature Completion & Final Testing

## 👨‍💻 Sobita Khadka – Database Management & Documentation
**✅ Work Completed**
- Verified that the `DELETE` query would not break foreign keys.
- Prepared the final project screenshots for the README.
- Updated the `README.md` with the project overview, technologies, and setup instructions.

**⚠️ Problems Faced**
- Ensuring the repository was clean and `.env` was not pushed to GitHub.

**🎯 Next Steps**
- Final submission on Moodle.

## 👨‍💻 Milan Thapa – Student Module and Backend
**✅ Work Completed**
- Added `update_student` and `delete_student` functions to `student_operations.py`.
- Built the "Manage Students" page in Streamlit with a dropdown to select and edit/delete students.
- Added a search bar to the "View Students" page.
- Fixed a visual bug where deleted database IDs created gaps in the table (used Pandas to show sequential row numbers instead).

**⚠️ Problems Faced**
- Streamlit's `date_input` required a Python `date` object, so we had to use `pd.to_datetime()` to format the MySQL data.

**🎯 Next Steps**
- Final submission and presentation preparation.

---

### 📌 Week 6 – Team Summary
- Completed the full CRUD (Create, Read, Update, Delete) functionality.
- Enhanced the UI with a search bar and a manage students page.
- Finalized documentation and screenshots for submission.

---

### 📈 Overall Project Progress

| Week | Main Activity | Status |
|---|---|---|
| Week 1 | Project planning and requirements | Completed |
| Week 2 | Python and MySQL practice | Completed |
| Week 3 | Database integration & UI | Completed |
| Week 4 | Validation and Error Handling | Completed |
| Week 5 | Automated Testing (pytest) | Completed |
| Week 6 | Feature completion and final testing | Completed |
| Week 7 | Documentation and final submission | Completed |