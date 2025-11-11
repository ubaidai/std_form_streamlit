import pandas as pd
import streamlit as st

st.set_page_config(page_title="std_form", layout="centered")
st.title("Student Form")
st.write("Write your name and marks")
with st.form("marks_form"):
    name = st.text_input("Student Name", value="")
    python = st.number_input("Enter python marks(OUT OF 100)", min_value=0, max_value=100)
    C = st.number_input("Enter C marks(OUT OF 100)", min_value=0, max_value=100)
    R = st.number_input("Enter R marks(OUT OF 100)", min_value=0, max_value=100)
    sumbit_button = st.form_submit_button("Submit")    

    def std_percentage(marks):
        return round(sum(marks)/300)*100
    
    
    def std_grade(pct):
        if  pct >= 80:
            return "A"
        elif pct >= 60:
            return "B"
        elif pct >= 40:
            return "C"
        else:
            return "F"
        
    if sumbit_button:
        marks = [python, C, R]
        percentage = std_percentage(marks)
        grade = std_grade(percentage)
        st.subheader(f"Student Name is: {name}")
        st.write(f"You Percentage is: {percentage}% ")
        st.write(f"Your Grade is: {grade}")
    
    marks = [python, C, R]

    if sumbit_button:
        data = {
            "Student Name": [name],
            "Python Marks": [python],
            "C Marks": [C],
            "R Marks": [R],
            "Percentage": [std_percentage(marks)],
            "Grade": [std_grade(std_percentage(marks))]
        }

    df = pd.DataFrame(data)
    st.table(df)