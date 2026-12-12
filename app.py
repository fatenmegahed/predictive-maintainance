import streamlit as st
st.title('this is my first app')
st.header('hello')
st.write('welcome')

import pandas as pd
file_uploaded=st.file_uploader(r'C:\Users\TECHNO\Downloads\predictive-maintainance.csv',type=['csv'])

if file_uploaded is not None:
    df = pd.read_csv(file_uploaded)
    #st.success('file upload successfully')
    st.dataframe(df,hide_index=True)
    st.header('dataset review')
    st.write('df')
    st.header('summery statistics')
    st.dataframe(df.describe())
else:
    st.warning('please upload the file')

usern =st.text_input('please enter your name')
age =st.slider('select your age:',11,100,22)
dep= st.selectbox('select your department:',('marketing','web'))
lang=st.multiselect('select your lang',['r','python','c'])

if st.button('submet information'):
    st.write(f'name:{usern}')
    st.write(f'age:{age}')
    st.write(f'dep:{dep}')
    st.write(f'lang:{lang}')


