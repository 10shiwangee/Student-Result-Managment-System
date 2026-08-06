import streamlit as st

st.set_page_config(
    page_title="Student Result Management System",
    page_icon="🎓",
    layout="wide"
)

# Store data
if "students" not in st.session_state:
    st.session_state.students = {}

students = st.session_state.students

st.title("🎓 Student Result Management System")
st.markdown("### Manage Student Records Easily")

menu = st.sidebar.selectbox(
    "Select Operation",
    [
        "Add Student",
        "Display Students",
        "Search Student",
        "Find Topper",
        "Calculate Average",
        "Delete Student",
        "Update Student",
        "Show Grades"
    ]
)

# ---------------- Add Student ---------------- #

if menu == "Add Student":

    st.header("➕ Add Student")

    name = st.text_input("Student Name")
    marks = st.number_input("Marks", min_value=0, max_value=100)

    if st.button("Add Student"):

        if name.strip() == "":
            st.warning("Please enter a student name.")

        else:
            students[name] = marks
            st.success("✅ Student Added Successfully!")

# ---------------- Display Students ---------------- #

elif menu == "Display Students":

    st.header("📋 Student Records")

    if students:

        st.write("| Student | Marks |")
        st.write("|---------|-------|")

        for name, marks in students.items():
            st.write(f"| {name} | {marks} |")

    else:
        st.warning("No Student Records Found.")

# ---------------- Search Student ---------------- #

elif menu == "Search Student":

    st.header("🔍 Search Student")

    name = st.text_input("Enter Student Name")

    if st.button("Search"):

        if name in students:
            st.success(f"Marks : {students[name]}")

        else:
            st.error("Student Not Found")

# ---------------- Find Topper ---------------- #

elif menu == "Find Topper":

    st.header("🏆 Topper")

    if students:

        highest = max(students.values())

        toppers = []

        for name, marks in students.items():
            if marks == highest:
                toppers.append(name)

        st.success(f"Topper(s): {', '.join(toppers)}")
        st.info(f"Highest Marks : {highest}")

    else:
        st.warning("No Student Records")

# ---------------- Average ---------------- #

elif menu == "Calculate Average":

    st.header("📈 Average Marks")

    if students:

        average = sum(students.values()) / len(students)

        st.metric("Average Marks", round(average, 2))

    else:
        st.warning("No Student Records")

# ---------------- Delete ---------------- #

elif menu == "Delete Student":

    st.header("🗑️ Delete Student")

    name = st.text_input("Student Name")

    if st.button("Delete"):

        if name in students:

            del students[name]

            st.success("Student Deleted Successfully")

        else:

            st.error("Student Not Found")

# ---------------- Update ---------------- #

elif menu == "Update Student":

    st.header("✏️ Update Student")

    name = st.text_input("Student Name")

    new_marks = st.number_input("New Marks", min_value=0, max_value=100)

    if st.button("Update"):

        if name in students:

            students[name] = new_marks

            st.success("Marks Updated Successfully")

        else:

            st.error("Student Not Found")

# ---------------- Grades ---------------- #

elif menu == "Show Grades":

    st.header("📝 Grade Report")

    if students:

        st.write("| Student | Marks | Grade |")
        st.write("|---------|-------|-------|")

        for name, marks in students.items():

            if marks >= 90:
                grade = "A"

            elif marks >= 80:
                grade = "B"

            elif marks >= 70:
                grade = "C"

            elif marks >= 60:
                grade = "D"

            else:
                grade = "F"

            st.write(f"| {name} | {marks} | {grade} |")

    else:

        st.warning("No Student Records Found.")