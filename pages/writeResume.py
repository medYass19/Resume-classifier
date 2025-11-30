import streamlit as st
from  model_loader import load_pipeline
import pickle
import re
from sklearn.preprocessing import LabelEncoder 
import pandas
st.markdown("""
**Paste your resume content below** 👇  
This can include your work experience, education, and skills.

✅ Make sure:
- The resume is in **English**
- You include as much detail as possible

🧠 Our AI model will suggest the job that best fits your profile.
""")

input_resume=st.text_area('write your resume here to predict','')

data=pickle.load(open(r"/Users/medyas/Desktop/resumePrediction_pipeline.sav","rb"))
def normalize_text(text):
    normalized_text=text.lower()
    normalized_text=re.sub(r'http\S+|www\.\S+', '',normalized_text)
    normalized_text=re.sub(r'\d+','',normalized_text)
    normalized_text=re.sub(r'[^\w\s]','', normalized_text) 
    normalized_text=normalized_text.strip()
    return normalized_text
le=le = LabelEncoder()

categories=['Data Science', 'HR', 'Advocate', 'Arts', 'Web Designing',
       'Mechanical Engineer', 'Sales', 'Health and fitness',
       'Civil Engineer', 'Java Developer', 'Business Analyst',
       'SAP Developer', 'Automation Testing', 'Electrical Engineering',
      'Operations Manager', 'Python Developer', 'DevOps Engineer',
   'Network Security Engineer', 'PMO', 'Database', 'Hadoop',
       'ETL Developer', 'DotNet Developer', 'Blockchain', 'Testing']
le.fit(categories)
normalized_text=normalize_text(input_resume)
vectorizer=data['vectorizer']
requiredText = vectorizer.transform([normalized_text])
model=data["model"]
predicted_category = model.predict(requiredText)
predicted_category_name = le.inverse_transform(predicted_category)[0]






st.success("Looks like your profile matches best with: " +predicted_category_name + " job career") 
