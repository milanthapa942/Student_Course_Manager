import streamlit as st
import pandas as pd
from student_operations import get_all_students, add_student, update_student, delete_student

# --- Setup Page ---
st.set_page_config(page_title="Student Manager", page_icon="🎓", layout="wide")

# --- Error Handling Function ---
def safe_call(action, function, *args, **kwargs):
    try:
        return True, function(*args, **kwargs)
    except ValueError as e:
        st.error(str(e)) 
    except Exception as e:
        st.error(f"Could not {action}. Details: {e}") 
    return False, None

# --- Main App ---
st.title("🎓 Student Course Manager")
st.subheader("Manage students and courses easily")

# Sidebar Navigation
menu = st.sidebar.selectbox("Menu", ["View Students", "Add Student", "Manage Students"])

# --- Page 1: View Students ---
if menu == "View Students":
    st.header("All Students")
    search_query = st.text_input("🔍 Search by name or email").lower().strip()
    
    ok, students = safe_call("load students", get_all_students)
    
    if ok and students:
        if search_query:
            filtered_students = []
            for s in students:
                full_name = f"{s[1]} {s[2]}".lower()
                if (search_query in full_name) or (search_query in s[3].lower()):
                    filtered_students.append(s)
            students_to_show = filtered_students
        else:
            students_to_show = students

        if students_to_show:
            df = pd.DataFrame(students_to_show, columns=["ID", "First Name", "Last Name", "Email", "Date of Birth"])
            
            # Create a sequential row number (1, 2, 3...) to hide the gaps after deleting
            df.insert(0, "No.", range(1, len(df) + 1)) 
            
            # Hide the real ID column and use width="stretch" (Updated from use_container_width)
            st.dataframe(
                df, 
                width="stretch", 
                hide_index=True, 
                column_config={"ID": None}
            )
        else:
            st.warning(f"No students found matching '{search_query}'.")
    elif ok:
        st.info("No students found in the database yet.")

# --- Page 2: Add Student ---
elif menu == "Add Student":
    st.header("Add New Student")
    
    with st.form("add_student_form"):
        first_name = st.text_input("First Name")
        last_name = st.text_input("Last Name")
        email = st.text_input("Email Address")
        dob = st.date_input("Date of Birth")
        phone = st.text_input("Phone Number (Optional)")
        
        submitted = st.form_submit_button("Save Student")
        
        if submitted:
            ok, _ = safe_call("add student", add_student, first_name, last_name, email, dob, phone)
            if ok:
                st.success(f"✅ Successfully added {first_name} {last_name}!")
                st.balloons()

# --- Page 3: Manage Students (Edit/Delete) ---
elif menu == "Manage Students":
    st.header("Edit or Delete Student")
    
    ok, students = safe_call("load students", get_all_students)
    
    if ok and students:
        # Create a dictionary to map the dropdown display text to the student data
        student_options = {f"ID {s[0]} - {s[1]} {s[2]}": s for s in students}
        
        # Dropdown to select a student
        selected_student_label = st.selectbox("Select a student", list(student_options.keys()))
        
        # Get the actual student data tuple based on the selection
        selected_student = student_options[selected_student_label]
        student_id = selected_student[0]
        
        st.divider()
        
        # Create two columns: one for editing, one for deleting
        col1, col2 = st.columns([2, 1])
        
        with col1:
            st.subheader("✏️ Edit Details")
            with st.form("edit_student_form"):
                # Pre-fill the text inputs with current data
                new_first_name = st.text_input("First Name", value=selected_student[1])
                new_last_name = st.text_input("Last Name", value=selected_student[2])
                new_email = st.text_input("Email Address", value=selected_student[3])
                
                # Streamlit expects a datetime.date object for date_input, so we parse the string
                current_dob = pd.to_datetime(selected_student[4]).date()
                new_dob = st.date_input("Date of Birth", value=current_dob)
                
                update_submitted = st.form_submit_button("Update Student")
                
                if update_submitted:
                    ok, _ = safe_call("update student", update_student, student_id, new_first_name, new_last_name, new_email, new_dob, None)
                    if ok:
                        st.success("✅ Student updated successfully!")
                        st.rerun() # Refresh the page to show the updated table
                        
        with col2:
            st.subheader("🗑️ Delete Student")
            st.warning("This action cannot be undone.")
            if st.button("Delete Student", type="primary"):
                ok, _ = safe_call("delete student", delete_student, student_id)
                if ok:
                    st.success("Student deleted.")
                    st.rerun() # Refresh the page
    elif ok:
        st.info("No students to manage yet.")