import pytest
from validation import validate_student, validate_student_id

# --- Tests for validate_student ---

def test_valid_student_data():
    """Test that perfectly valid data passes without errors."""
    first, last, email = validate_student(" Ram ", " Sharma ", "ram.sharma@email.com")
    assert first == "Ram"  # Checks that spaces were stripped
    assert last == "Sharma"
    assert email == "ram.sharma@email.com"

def test_empty_first_name_raises_error():
    """Test that an empty first name throws a ValueError."""
    with pytest.raises(ValueError, match="First name cannot be empty."):
        validate_student("", "Sharma", "ram@email.com")

def test_empty_last_name_raises_error():
    """Test that an empty last name throws a ValueError."""
    with pytest.raises(ValueError, match="Last name cannot be empty."):
        validate_student("Ram", "   ", "ram@email.com")

def test_invalid_email_raises_error():
    """Test that a badly formatted email throws a ValueError."""
    with pytest.raises(ValueError, match="Please enter a valid email address."):
        validate_student("Ram", "Sharma", "this-is-not-an-email")

# --- Tests for validate_student_id ---

def test_valid_student_id():
    """Test that a valid ID passes and is converted to an integer."""
    assert validate_student_id("5") == 5
    assert validate_student_id(10) == 10

def test_missing_student_id_raises_error():
    """Test that a missing ID throws a ValueError."""
    with pytest.raises(ValueError, match="Student ID is required."):
        validate_student_id(None)

def test_invalid_student_id_format_raises_error():
    """Test that a non-number ID throws a ValueError."""
    with pytest.raises(ValueError, match="Student ID must be a number."):
        validate_student_id("abc")