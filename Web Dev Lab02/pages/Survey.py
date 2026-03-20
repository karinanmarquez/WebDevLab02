# This creates the page for users to input data.
# The collected data should be appended to the 'data.csv' file.

import streamlit as st
import pandas as pd
import os # The 'os' module is used for file system operations (e.g. checking if a file exists).

# PAGE CONFIGURATION
st.set_page_config(
    page_title="Survey",
    page_icon="📝",
)

# PAGE TITLE AND USER DIRECTIONS
st.title("Data Collection Survey 📝")
st.write("Please fill out the form below to add your data to the dataset.")

# DATA INPUT FORM
# 'st.form' creates a container that groups input widgets.
# The form is submitted only when the user clicks the 'st.form_submit_button'.
# This is useful for preventing the app from re-running every time a widget is changed.
with st.form("survey_form"):
    # Create text input widgets for the user to enter data.
    # The first argument is the label that appears above the input box.
    albumInput = st.selectbox("Select your favorite Taylor Swift album:", ("Debut", "Fearless", "Speak Now", "Red", "1989", "reputation",
                              "folklore", "evermore", "Midnights", "The Tortured Poets Department", "The Life of a Showgirl"),
                              index = None, placeholder = "Select favorite TS album...")
    monHours = st.slider("Monday hours listening to Taylor Swift:", 0, 24)
    tueHours = st.slider("Tuesday hours listening to Taylor Swift:", 0, 24)
    wedHours = st.slider("Wednesday hours listening to Taylor Swift:", 0, 24)
    thurHours = st.slider("Thursday hours listening to Taylor Swift:", 0, 24)
    friHours = st.slider("Friday hours listening to Taylor Swift:", 0, 24)
    satHours = st.slider("Saturday hours listening to Taylor Swift:", 0, 24)
    sunHours = st.slider("Sunday hours listening to Taylor Swift:", 0, 24)
    totalHours = (monHours + tueHours + wedHours + thurHours + friHours + satHours + sunHours)
    avgHours = round(totalHours / 7, 2)

    # The submit button for the form.
    submitted = st.form_submit_button("Submit Data")

    # This block of code runs ONLY when the submit button is clicked.
    if submitted:
        # --- YOUR LOGIC GOES HERE ---
        # TO DO:
        # 1. Create a new row of data from 'category_input' and 'value_input'.
        # 2. Append this new row to the 'data.csv' file.
        #    - You can use pandas or Python's built-in 'csv' module.
        #    - Make sure to open the file in 'append' mode ('a').
        #    - Don't forget to add a newline character '\n' at the end.
        new_data = {"Monday":[monHours], "Tuesday":[tueHours], "Wednesday":[wedHours], "Thursday":[thurHours], "Friday":[friHours],
                    "Saturday":[satHours], "Sunday":[sunHours], "Total": [totalHours], "Average":[avgHours], "Album": [albumInput]}
        new_df = pd.DataFrame(new_data)

        file_exists = os.path.exists("data.csv") and os.path.getsize("data.csv") > 0
        new_df.to_csv("data.csv", mode="a", header=not file_exists, index=False)
        
        st.success("Your data has been submitted!")
        st.write(f"You entered: **Favorite TS Album:** {albumInput}, **Total Hours:** {totalHours}, **Average Hours:** {avgHours}")

        import json
        json_file = "data.json"
        if os.path.exists(json_file) and os.path.getsize(json_file) > 0:
            with open(json_file, "r") as f:
                all_data = json.load(f)
            if not isinstance(all_data, dict):
                all_data = {}
        else:
            all_data = {}

        entry_key = f"submission_{len(all_data) + 1}"
        all_data[entry_key] = {"Album":albumInput, "Hours":{"Monday":monHours, "Tuesday":tueHours, "Wednesday":wedHours,
                                                  "Thursday":thurHours, "Friday":friHours, "Saturday":satHours, "Sunday":sunHours},
                     "Total Hours":totalHours, "Average":avgHours}

        with open(json_file, "w") as f:
            json.dump(all_data, f, indent = 4)

