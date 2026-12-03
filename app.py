import json
import random
import string
from pathlib import Path

import streamlit as st

DATA_FILE = Path("data.json")
MAX_DEPOSIT = 10000

st.set_page_config(page_title="Bank Management System", page_icon="🏦", layout="centered")


# ---------------------------------------------------------------- data layer
def load_data():
    try:
        return json.loads(DATA_FILE.read_text())
    except Exception:
        return []


def save_data(data):
    DATA_FILE.write_text(json.dumps(data, indent=2))


def generate_account_no():
    chars = (
        random.choices(string.digits, k=3)
        + random.choices(string.ascii_letters, k=2)
        + random.choices("!@#$%^&*()", k=2)
    )
    random.shuffle(chars)
    return "".join(chars)


def find_user(data, account_no, pin):
    if not account_no or not pin.isdigit():
        return None
    for user in data:
        if user["account_no"] == account_no.strip() and user["pin"] == int(pin):
            return user
    return None


def notify_success(msg):
    st.toast(msg, icon="✅")
    st.success(msg)


def notify_error(msg):
    st.toast(msg, icon="❌")
    st.error(msg)


def login_fields(key):
    c1, c2 = st.columns(2)
    acc = c1.text_input("Account number", key=f"{key}_acc")
    pin = c2.text_input("4-digit PIN", type="password", max_chars=4, key=f"{key}_pin")
    return acc, pin


# ---------------------------------------------------------------- pages
def page_create():
    st.subheader("➕ Create account")
    with st.form("create_form", clear_on_submit=False):
        name = st.text_input("Full name")
        c1, c2 = st.columns(2)
        age = c1.number_input("Age", min_value=0, max_value=120, value=18, step=1)
        contact = c2.text_input("Contact number")
        email = st.text_input("Email")
        pin = st.text_input("Choose a 4-digit PIN", type="password", max_chars=4)
        submitted = st.form_submit_button("Create account", use_container_width=True)

    if not submitted:
        return

    if not name.strip():
        return notify_error("Name is required.")
    if age < 18:
        return notify_error("You must be 18 or older to open an account.")
    if not contact.isdigit():
        return notify_error("Contact number must contain digits only.")
    if "@" not in email or "." not in email:
        return notify_error("Please enter a valid email.")
    if not (pin.isdigit() and len(pin) == 4):
        return notify_error("PIN must be exactly 4 digits.")

    data = load_data()
    info = {
        "name": name.strip(),
        "age": int(age),
        "contact": int(contact),
        "email": email.strip(),
        "pin": int(pin),
        "account_no": generate_account_no(),
        "balance": 0,
    }
    data.append(info)
    save_data(data)

    notify_success("Bank account created successfully!")
    st.balloons()
    st.info(f"Your account number: **{info['account_no']}** — save it, you need it to log in.")
    st.code(info["account_no"], language=None)


def page_deposit():
    st.subheader("💰 Deposit money")
    acc, pin = login_fields("dep")
    amount = st.number_input(f"Amount (max {MAX_DEPOSIT})", min_value=0, step=100, key="dep_amt")
    if st.button("Deposit", use_container_width=True):
        data = load_data()
        user = find_user(data, acc, pin)
        if not user:
            return notify_error("No such user exists.")
        if amount <= 0 or amount > MAX_DEPOSIT:
            return notify_error(f"Amount must be between 1 and {MAX_DEPOSIT}.")
        user["balance"] += int(amount)
        save_data(data)
        notify_success(f"₹{int(amount)} deposited successfully! New balance: ₹{user['balance']}")


def page_withdraw():
    st.subheader("🏧 Withdraw money")
    acc, pin = login_fields("wd")
    amount = st.number_input("Amount", min_value=0, step=100, key="wd_amt")
    if st.button("Withdraw", use_container_width=True):
        data = load_data()
        user = find_user(data, acc, pin)
        if not user:
            return notify_error("No such user exists.")
        if amount <= 0:
            return notify_error("Enter an amount greater than 0.")
        if user["balance"] < amount:
            return notify_error("Insufficient funds.")
        user["balance"] -= int(amount)
        save_data(data)
        notify_success(f"₹{int(amount)} withdrawn successfully! New balance: ₹{user['balance']}")


def page_details():
    st.subheader("📄 Account details")
    acc, pin = login_fields("det")
    if st.button("Show details", use_container_width=True):
        user = find_user(load_data(), acc, pin)
        if not user:
            return notify_error("No such user exists.")
        st.toast("Details loaded", icon="📄")
        st.metric("Balance", f"₹{user['balance']}")
        st.table({k.replace("_", " ").title(): [str(v)] for k, v in user.items() if k != "pin"})


def page_update():
    st.subheader("✏️ Update details")
    st.caption("Account number and balance cannot be changed. Leave a field empty to keep it as is.")
    acc, pin = login_fields("upd")
    with st.form("update_form"):
        name = st.text_input("New name")
        c1, c2 = st.columns(2)
        age = c1.text_input("New age")
        contact = c2.text_input("New contact")
        email = st.text_input("New email")
        new_pin = st.text_input("New 4-digit PIN", type="password", max_chars=4)
        submitted = st.form_submit_button("Update", use_container_width=True)

    if not submitted:
        return

    data = load_data()
    user = find_user(data, acc, pin)
    if not user:
        return notify_error("No such user exists.")

    if age:
        if not age.isdigit() or int(age) < 18:
            return notify_error("Age must be a number, 18 or above.")
        user["age"] = int(age)
    if contact:
        if not contact.isdigit():
            return notify_error("Contact must contain digits only.")
        user["contact"] = int(contact)
    if new_pin:
        if not (new_pin.isdigit() and len(new_pin) == 4):
            return notify_error("PIN must be exactly 4 digits.")
        user["pin"] = int(new_pin)
    if name.strip():
        user["name"] = name.strip()
    if email.strip():
        user["email"] = email.strip()

    save_data(data)
    notify_success("Details updated successfully!")


def page_delete():
    st.subheader("🗑️ Delete account")
    acc, pin = login_fields("del")
    confirm = st.checkbox("I really want to delete my account permanently")
    if st.button("Delete account", type="primary", use_container_width=True):
        data = load_data()
        user = find_user(data, acc, pin)
        if not user:
            return notify_error("No such user exists.")
        if not confirm:
            return st.toast("Deletion cancelled — tick the confirmation box first.", icon="⚠️")
        data.remove(user)
        save_data(data)
        notify_success("User deleted successfully.")


# ---------------------------------------------------------------- layout
st.title("🏦 Bank Management System")

PAGES = {
    "Create account": page_create,
    "Deposit money": page_deposit,
    "Withdraw money": page_withdraw,
    "Show details": page_details,
    "Update details": page_update,
    "Delete account": page_delete,
}
choice = st.sidebar.radio("Menu", list(PAGES.keys()))
st.sidebar.caption(f"Total accounts: {len(load_data())}")
PAGES[choice]()