import streamlit as st

# Callback function to reset the selected name
def reset_selection():
    st.session_state["selected_name"] = "Pilih nama..."  # Reset the selectbox to its default value

st.title("Demo Session State & Callback")

# Create a list of names for the selectbox
name_options = ["Pilih nama...", "Budi", "Siti", "Joko", "Ani"]

# Selectbox widget with a key to store its value in session state
selected_name = st.selectbox(
    "Pilih nama:", 
    options=name_options, 
    key="selected_name"
)

# Checkbox widget to show the greeting
# The greeting will only appear if the checkbox is checked and a valid name is selected
if st.checkbox("Sapa", disabled=(st.session_state.selected_name == "Pilih nama...")):
    st.write(f"Halo, {st.session_state.selected_name} 👋")

# Reset button with a callback function
st.button("Reset", on_click=reset_selection)