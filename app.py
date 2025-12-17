import streamlit as st

st.set_page_config(page_title="Student Grade Calculator", layout="centered")

st.title("📚 Student Grade Calculator")
st.markdown("---")

# Number of subjects
num_subjects = st.number_input("Enter number of subjects:", min_value=1, max_value=20, step=1)

st.markdown("---")

# Input marks for each subject
marks = []
st.subheader("Enter marks for each subject (out of 100):")

cols = st.columns(2)
for i in range(num_subjects):
    col = cols[i % 2]
    with col:
        mark = st.number_input(
            f"Subject {i + 1}:",
            min_value=0,
            max_value=100,
            step=1,
            key=f"subject_{i}"
        )
        marks.append(mark)

st.markdown("---")

# Calculate percentage and grade
if st.button("📊 Calculate Result", use_container_width=True):
    if len(marks) == num_subjects:
        total_marks = sum(marks)
        max_marks = num_subjects * 100
        percentage = (total_marks / max_marks) * 100
        
        # Determine grade
        if percentage >= 90:
            grade = "A+"
            color = "🟢"
        elif percentage >= 80:
            grade = "A"
            color = "🟢"
        elif percentage >= 70:
            grade = "B"
            color = "🔵"
        elif percentage >= 60:
            grade = "C"
            color = "🟡"
        elif percentage >= 50:
            grade = "D"
            color = "🟠"
        else:
            grade = "F"
            color = "🔴"
        
        # Display results
        st.markdown("---")
        st.subheader("📈 Results")
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Total Marks", f"{total_marks}/{max_marks}")
        with col2:
            st.metric("Percentage", f"{percentage:.2f}%")
        with col3:
            st.metric("Grade", f"{color} {grade}")
        
        # Display marks breakdown
        st.subheader("📋 Marks Breakdown:")
        for i, mark in enumerate(marks, 1):
            st.write(f"Subject {i}: **{mark}/100**")
