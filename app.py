import os
import streamlit as st
from langchain_google_genai import ChatGoogleGenerativeAI
import pandas as pd
# Lets get the API Key from the windows enviroment
gemini_api_key = os.getenv('Google_api_key1')

# Lets configure the model
model = ChatGoogleGenerativeAI(
    model = 'gemini-2.5-flash-lite',
    api_key = gemini_api_key)

# Design the UI

st.title(':orange[HealthifyMe:] :grey[Your Personal Health Assistant]')
st.markdown('''This application will assist you to get better and customized health advice. You can ask your health related isseues and get the
            personalised guidance.''')
st.write( '''
Follow these steps:-
* Enter you details in sidebar
* Rate your activity and fitness on the scale of 0-5
* Submit your details 
* Ask your question on the main page
* Click generate and relax
''')

# Lets design the sidebar for all the user parameters

st.sidebar.header(':orange[Enter Your Details]')
name = st.sidebar.text_input('Enter your name')
gender = st.sidebar.selectbox('Select you gender',['Male','Female'])
age = st.sidebar.text_input('Enter your age')
weight = st.sidebar.text_input('Enter you weight in Kgs')
height = st.sidebar.text_input('Enter your height in Cms')
bmi = pd.to_numeric(weight)/((pd.to_numeric(height)/100)**2)
active = st.sidebar.slider('Rate your activity(0-5)',0,5,step=1)
fitness = st.sidebar.slider('Rate your fitness(0-5)',0,5,step=1)

if st.sidebar.button('Submit'):
    st.sidebar.write(f'{name}, your BMI is {round(bmi)}kg/m2')

# Lets use the gemini model to generate the report
user_input = st.text_input('Ask me your question')

prompt = f'''
<Role> You are an expert in Health and Wellness and has 20+ years experience in guiding people.
<Goal> Generate the customized report addressing the problem the user has asked. Here is the question that user has asked : {user_input}
<Context> Here are the details that the user has provided -
name ={name},
age={age}
height={height}
weight={weight}
bmi={bmi}
activity rating (0-5)={active}
fitness rating (0-5)={fitness}

<Format> Following should be the outline of the report, in the sequence provided
* Start with 2 line comment on the details which user has provided.
* Explain what the problem could be on the basis of input the user has provided.
* Suggest the possible reasons for the input provided
* What are the possible solutions and tips
* Mention what kind of doctor the user should consult if needed.
* Mention any change in the diet which is required
* At last create a 5 line final summary of all the things that has been discussed in the report

<Instructions> 
* Use bullet points wherever possible.
* Create tables to represent any data wherever possible.
* Strictly do not advice any medicine.
<Style> Be polite and indulgent in tone
'''

if st.button('Generate'):
    response = model.invoke(prompt)
    st.write(response.content)

