import streamlit as st
import pandas as pd

def main():
    st.title("Streamlit Forms and Salary Calculator")
    menu = ["Home", "About"]
    choice = st.sidebar.selectbox("Menu", menu)

    if choice == "Home":
        st.subheader("Forms Tutorial")

        #  Method 1: Contexxt manager approach (with)
        with st.form(key='form1'):
            firstname = st.text_input("Firstname")
            lastname = st.text_input("Lastname")
            dob = st.date_input("Date of Birth")

            # Important
            submit_button = st.form_submit_button(label='Submit')

        # Results can be either form or outside
        if submit_button:
            st.success("Hello {} you have successfully submitted the form".format(firstname))

            
        # Method 2: 
        form2 = st.form(key='form2')
        username = form2.text_input("Username")
        jobtype = form2.selectbox("Job", ["Dev", "Data Scientist", "Doctor"])
        

        submit_button2 = form2.form_submit_button("Login")

        if submit_button2:
            st.write(username.upper())

    else:
        st.subheader("About")



if __name__ == "__main__":
    main()