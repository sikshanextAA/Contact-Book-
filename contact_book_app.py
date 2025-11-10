# contact_book_app.py

import streamlit as st

# --- Page Configuration ---
st.set_page_config(
    page_title="Contact Book",
    page_icon="📔",
    layout="centered"
)

# --- Session State Initialization ---
# This is crucial for storing the contacts list between user interactions.
if 'contacts' not in st.session_state:
    # Initialize with a few example contacts
    st.session_state.contacts = [
        {'Name': 'Alice', 'Phone': '123-456-7890', 'Email': 'alice@email.com'},
        {'Name': 'Bob', 'Phone': '987-654-3210', 'Email': 'bob@email.com'}
    ]

# --- App Title ---
st.title("📔 My Contact Book")
st.write("A simple app to manage your contacts.")


# --- Section 1: Add a New Contact ---
st.header("Add a New Contact")

# Use a form to group the inputs and the submission button
with st.form("add_contact_form", clear_on_submit=True):
    name = st.text_input("Name")
    phone = st.text_input("Phone Number")
    email = st.text_input("Email Address")
    
    # The submit button for the form
    submitted = st.form_submit_button("Add Contact")
    
    # Logic to run when the form is submitted
    if submitted:
        if not name:
            st.error("Name is a required field.")
        else:
            # Create a new contact dictionary
            new_contact = {'Name': name, 'Phone': phone, 'Email': email}
            # Add it to our list in the session state
            st.session_state.contacts.append(new_contact)
            st.success(f"Contact '{name}' added successfully!")


# --- Section 2: View and Manage Contacts ---
st.divider() # Adds a visual separator
st.header("My Contacts")

# --- Search Functionality ---
search_term = st.text_input("Search contacts by name")

# Filter the contacts based on the search term
filtered_contacts = [
    contact for contact in st.session_state.contacts 
    if search_term.lower() in contact['Name'].lower()
]

# --- Display Contacts ---
if not filtered_contacts:
    if search_term:
        st.warning(f"No contacts found with the name '{search_term}'.")
    else:
        st.info("Your contact book is empty. Add a contact above to get started.")
else:
    # Display each contact in an expander
    for index, contact in enumerate(filtered_contacts):
        with st.expander(f"**{contact['Name']}**"):
            st.write(f"**Phone:** {contact.get('Phone', 'N/A')}")
            st.write(f"**Email:** {contact.get('Email', 'N/A')}")
            
            # Delete button for each contact
            # The key must be unique for Streamlit to handle each button correctly
            if st.button("Delete Contact", key=f"delete_{index}_{contact['Name']}", type="secondary"):
                # Find the original contact in the main list and remove it
                original_contact_to_remove = next(item for item in st.session_state.contacts if item == contact)
                st.session_state.contacts.remove(original_contact_to_remove)
                st.rerun() # Rerun the app to refresh the list instantly