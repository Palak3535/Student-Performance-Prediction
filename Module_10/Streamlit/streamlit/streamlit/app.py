#streamlit

#%%
# import streamlit as st

# #title
# st.title("My first streamlit application")

# #text to print 
# st.write("Welcome new user!!")

# # taking an input from user
# name = st.text_input("enter your name:")

# # how to create a button
# if st.button("SUBMIT"):
#     # st.write(f"Hello; {name}")
#     st.success(f"Hello; {name}")

#%%
# Main File Python - app.py file
 
import streamlit as st
 
st.set_page_config(page_title = "Multi-Page App", page_icon = "📘") 

st.title("Main App Page") 

st.write("Welcome to the Multi-Page Application")
 
st.sidebar.success("Select a page Above")

 