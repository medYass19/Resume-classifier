import streamlit as st
st.title('WELCOME TO MY RESUME SUMMARIZER')
pg1=st.Page("pages/writeResume.py" ,title="Write your resume", icon=":material/add_circle:")
pg2=st.Page("pages/uploadResume.py" ,title="upload your resume", icon=":material/add_circle:")
pg = st.navigation([pg1, pg2])
pg.run()

