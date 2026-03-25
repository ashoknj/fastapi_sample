import streamlit as st
import requests

BASE_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="Items Client", layout="wide")
st.title("Items Manager")


def fetch_items():
    try:
        r = requests.get(f"{BASE_URL}/items")
        r.raise_for_status()
        return r.json()
    except requests.exceptions.ConnectionError:
        st.error("Cannot connect to the API. Make sure the FastAPI server is running on http://127.0.0.1:8000")
        return []


# --- List Items ---
st.header("All Items")
if st.button("Refresh"):
    st.rerun()

items = fetch_items()
if items:
    st.table(items)
else:
    st.info("No items found.")

st.divider()

# --- Create Item ---
st.header("Create Item")
with st.form("create_form"):
    name = st.text_input("Name")
    description = st.text_input("Description (optional)")
    price = st.number_input("Price", min_value=0.0, format="%.2f")
    submitted = st.form_submit_button("Create")

if submitted:
    if not name:
        st.warning("Name is required.")
    else:
        payload = {"name": name, "description": description or None, "price": price}
        r = requests.post(f"{BASE_URL}/items", json=payload)
        if r.status_code == 201:
            st.success(f"Created item with ID {r.json()['id']}")
            st.rerun()
        else:
            st.error(f"Error: {r.text}")

st.divider()

# --- Update Item ---
st.header("Update Item")
with st.form("update_form"):
    update_id = st.number_input("Item ID", min_value=1, step=1, key="update_id")
    new_name = st.text_input("New Name")
    new_description = st.text_input("New Description (optional)")
    new_price = st.number_input("New Price", min_value=0.0, format="%.2f", key="update_price")
    update_submitted = st.form_submit_button("Update")

if update_submitted:
    if not new_name:
        st.warning("Name is required.")
    else:
        payload = {"name": new_name, "description": new_description or None, "price": new_price}
        r = requests.put(f"{BASE_URL}/items/{int(update_id)}", json=payload)
        if r.status_code == 200:
            st.success(f"Updated item {int(update_id)}")
            st.rerun()
        elif r.status_code == 404:
            st.error(f"Item {int(update_id)} not found.")
        else:
            st.error(f"Error: {r.text}")

st.divider()

# --- Delete Item ---
st.header("Delete Item")
with st.form("delete_form"):
    delete_id = st.number_input("Item ID to delete", min_value=1, step=1, key="delete_id")
    delete_submitted = st.form_submit_button("Delete", type="primary")

if delete_submitted:
    r = requests.delete(f"{BASE_URL}/items/{int(delete_id)}")
    if r.status_code == 200:
        st.success(f"Deleted item {int(delete_id)}")
        st.rerun()
    elif r.status_code == 404:
        st.error(f"Item {int(delete_id)} not found.")
    else:
        st.error(f"Error: {r.text}")
