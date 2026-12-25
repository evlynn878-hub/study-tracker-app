import streamlit as st
import os
from datetime import date
st.title("My 2027 Reset Study Tracker")
st.write("Track daily Bio-Maths goals and Sunday app coding!")
subject=st.selectbox("Pick Subject", ["Maths", "Physics", "Chemistry","Biology", "App Coding"])
hours=st.slider("Hours Studied Today", 0.5,6.0,1.5, step=0.5)
note=st.text_input("What topic did you finish?")
if st.button("Save Progress"):
    with open("study_log.txt", "a") as file:
        file.write(f"{date.todat()} / {subject} / {hours}hrz / {note}\n")
    st.success(f"Saved: {hours} hrz of {subject}!")
    st.balloons()
st.subheader("Saved Study Log")
if os.path.exists("study_log.txt"):
    with open("study_log.txt", "r") as file:
        st.text(file.read())
else:
    st.info("No logs et. Add your first study session above!")
