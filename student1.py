import streamlit as st

class Student:
    def __init__(self, roll, name, course, marks):
        self.roll = roll
        self.name = name
        self.course = course
        self.marks = marks

    def show(self):
        st.write(f"*Roll:* {self.roll}  |  *Name:* {self.name}  |  *Course:* {self.course}  |  *Marks:* {self.marks}")


class StudentManagement:
    def __init__(self):
        if "students" not in st.session_state:
            st.session_state.students = []

        self.users = st.session_state
        self.students = st.session_state.students

    def add_student(self):
        st.subheader("Add Student")

        roll = st.text_input("Enter Roll No:")
        name = st.text_input("Enter Name:")
        course = st.text_input("Enter Course:")
        marks = st.number_input("Enter Marks:", min_value=0, step=1)

        if st.button("Add Student"):
            s = Student(roll, name, course, marks)
            self.students.append(s)
            st.success("Student Added Successfully!")

    def show_all(self):
        st.subheader("All Students List")

        if not self.students:
            st.warning("No Students Found!")
            return
        
        for s in self.students:
            s.show()

    def search_student(self):
        st.subheader("Search Student")
        roll = st.text_input("Enter Roll to Search:")

        if st.button("Search"):
            for s in self.students:
                if s.roll == roll:
                    st.success("Student Found!")
                    s.show()
                    return
            st.error("Student Not Found!")

    def update_student(self):
        st.subheader("Update Student")
        roll = st.text_input("Enter Roll to Update:")

        if st.button("Search Student"):
            for s in self.students:
                if s.roll == roll:
                    st.info("Enter New Details")
                    name = st.text_input("New Name:", value=s.name)
                    course = st.text_input("New Course:", value=s.course)
                    marks = st.number_input("New Marks:", min_value=0, step=1, value=s.marks)

                    if st.button("Update"):
                        s.name = name
                        s.course = course
                        s.marks = marks
                        st.success("Updated Successfully!")
                    return
            st.error("Student Not Found!")

    def delete_student(self):
        st.subheader("Delete Student")
        roll = st.text_input("Enter Roll to Delete:")

        if st.button("Delete"):
            for s in self.students:
                if s.roll == roll:
                    self.students.remove(s)
                    st.success("Deleted Successfully!")
                    return
            st.error("Student Not Found!")

    def menu(self):
        st.title("📘 Student Management System")

        choice = st.sidebar.selectbox("Menu", [
            "Add Student",
            "Show All Students",
            "Search Student",
            "Update Student",
            "Delete Student"
        ])

        if choice == "Add Student":
            self.add_student()
        elif choice == "Show All Students":
            self.show_all()
        elif choice == "Search Student":
            self.search_student()
        elif choice == "Update Student":
            self.update_student()
        elif choice == "Delete Student":
            self.delete_student()


# Run Streamlit App
if __name__ == "__main__":
    app = StudentManagement()
    app.menu()
