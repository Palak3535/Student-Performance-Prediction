# 1. Sidebar navigation 

# 2. Text input & sliders

# 3. Data & tables 

# 4. Image & Video 

# 5. Form handling 

# 6. layout  
 
import streamlit as st 

import pandas as pd
 
# page config. 

st.set_page_config(

    page_title = "UI Demo App", 

    page_icon = "icon.png",

    layout = "wide" 

)
 
# title 

st.title("Streamlit User Interface App")
 
# sidebar 

st.sidebar.header("Navigation") 

option = st.sidebar.radio("Go to :", ["Home", "Data", "Media", "Form", "Counter"])
 
# Home  

if option == "Home": 

    st.header("Home") 

    st.write("Welcome to Streamlit UI Home Page")  
 
    name = st.text_input("Enter your name") 

    age = st.slider("Select Your Age:", 1,100)
 
    if st.button("Greet"):

        st.success(f"Hello {name}, you are {age} old.!!")
 
 
    

 # Data 

elif option == "Data":

    st.header("Data page") 

    df = pd.DataFrame({

        "Name": ["Maira", "Deepkia", "Arpita", "Mala"], 

        "Marks" : [45,46,48,49]

    }) 

    st.dataframe(df) 

    st.table(df) 

    st.subheader("Charts")

    st.line_chart(df.set_index("Name"))

 # Media 

elif option == "Media": 

    st.header("Play Media")
 
    st.image("pic.png")

    st.video("mov_bbb.mp4")
 

 #  Form 

elif option == "Form": 

    st.header("Edunet Application Form")  
 
    with st.form("user_form"): 

        username = st.text_input("Enter your username:")

        password = st.text_input("Password", type="password") 

        submit = st.form_submit_button("Login")

    if submit: 

        st.success(f"Hello, {username} Welcome to Edunet.!")   


# Counter

elif option == "Counter":

    st.header("Counter")  
 
    if "count" not in st.session_state: 

        st.session_state.count = 0 

    col1, col2 = st.columns(2)
 
    with col1:

        if st.button("Incress"):

            st.session_state.count +=1 

    with col2:

        if st.button("Decress"): 

            st.session_state.count -=1

    st.write("Current count:", st.session_state.count) 
 

#%%