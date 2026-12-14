# Team Workflow – Student Course Manager

## 1. Team Members and Main Responsibilities

### Sobita Khadka – Database Management, Testing & Documentation
- Maintain the MySQL `student_manager` database.
- Ensure foreign key constraints and relationships are working correctly.
- Write automated tests using `pytest` for validation logic.
- Maintain the GitHub repository and prepare/update the `README.md`.
- Coordinate team contributions and prepare the final presentation.

### Milan Thapa – Student Module, Backend & UI
- Develop reusable Python functions for the MySQL connection (`database.py`).
- Implement backend CRUD operations for Students (`student_operations.py`).
- Implement data validation rules (`validation.py`).
- Develop the main Streamlit app pages and forms (`app.py`).
- Manage the `courses` table and backend functions to list courses for the UI.

---

## 2. Team Collaboration Rules
1. Each member takes responsibility for their assigned module.
2. Communicate regularly via chat/meetings.
3. Commit and push code to GitHub regularly (at least twice a week).
4. Use Pull Requests (PRs) for code review before merging.
5. **Never push sensitive data** (like the `.env` file containing database passwords) to GitHub.
6. Test code locally before pushing.
7. All members must participate in integration testing.

---

## 3. Project Communication and GitHub Workflow
- GitHub is used for version control, code sharing, and documentation.
- Code must be modular (separate files for database connection, operations, validation, and UI).
- Updates to the database schema must be communicated to all members.
- Review the overall project progress regularly and adjust scope if needed.
- If a bug is found, the team member who wrote the code is responsible for debugging it, with help from the other member.