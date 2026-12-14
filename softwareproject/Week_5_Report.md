# Software Development – Week 5 Progress Report

**Group Members:**

1. Sobita Khadka
2. Milan Thapa


**Week:** Week 5  
**Topic:** Finding and Preventing Bugs (Automated Testing with pytest)

# 1. Introduction

During Week 5, we focused on software quality and bug prevention. We learned how to write automated tests using pytest to ensure that our validation logic and database connections work correctly every time we make changes to the code.

# 2. Work Completed

Installing Pytest: We installed pytest into our virtual environment and created a dedicated tests folder.
Unit Testing: We wrote tests in test_validation.py to check edge cases. For example, we tested that empty names, invalid emails, and missing IDs correctly raise a ValueError.
Integration Testing: We wrote a test in test_integration_db.py that connects to the real MySQL database to confirm that our .env credentials are correct and the server is reachable.
Bug Fixing: Pytest helped us find a mismatch in our error messages. Our test expected "Invalid email", but the code returned "Please enter a valid email address." We fixed the code so the tests passed.
# 3. Technologies and Tools

Technology / Tool	Purpose
Pytest	Automated testing framework
Python	Backend programming

# 4. Division of Team Responsibilities

[Sobita Khadka] – Testing and Documentation: Wrote the integration tests to verify database connections and documented the pytest output.
[Milan Thapa] – Student Module and Backend: Wrote the unit tests for the validation logic and fixed the bugs discovered by the test suite.

# 5. Problems and Challenges

Terminal Commands: We initially ran python -m pytest which failed on Mac. We learned to use python3 -m pytest -v.
Import Errors: When we moved our tests into a tests/ folder, Python could not find our main files. We solved this by creating a pytest.ini file and using sys.path to tell Python where the root folder was.

# 6. Learning Outcomes

By the end of Week 5, our group:

Understood the difference between manual testing and automated testing.
Learned how to use assert statements and pytest.raises().
Successfully achieved a passing test suite (e.g., 14 passed), proving our application is reliable.

## 7. Testing
All automated tests passed successfully.
![Pytest Results](../ApplicationScreenshots/pytest_passed.png)

# 8. Conclusion

Week 5 was a major milestone. Writing automated tests gave us confidence in our code. We now know that if we accidentally break the validation logic in the future, our tests will immediately catch the error.