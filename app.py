import streamlit as st
from hello import Bank

st.set_page_config(page_title="Simple Bank App", layout="centered")

st.markdown(
    """
    <style>
    .stApp {
        background: linear-gradient(135deg, #eef6ff 0%, #f8fbff 50%, #e9fff8 100%);
    }

    .bank-hero {
        padding: 2.2rem 2rem;
        margin-bottom: 1.5rem;
        border-radius: 24px;
        color: white;
        background: linear-gradient(120deg, #0b3b60, #087e8b);
        box-shadow: 0 12px 32px rgba(11, 59, 96, 0.22);
    }

    .bank-hero h1 {
        margin: 0;
        font-size: 2.4rem;
        letter-spacing: -0.03em;
    }

    .bank-hero p {
        margin: 0.55rem 0 0;
        color: #d8f3f5;
        font-size: 1.05rem;
    }

    [data-testid="stSidebar"] {
        background: linear-gradient(140deg, #0b3b60, #07536a);
    }

    [data-testid="stSidebar"] * {
        color: dark black;
    }

    [data-testid="stSidebar"] [data-baseweb="select"] {
        background: rgba(255, 255, 255, 0.12);
        border-radius: 12px;
    }

    [data-testid="stForm"],
    [data-testid="stVerticalBlockBorderWrapper"] {
        background: rgba(255, 255, 255, 0.82);
        border: 1px solid rgba(11, 59, 96, 0.10);
        border-radius: 18px;
        padding: 1.35rem;
        box-shadow: 0 8px 24px rgba(11, 59, 96, 0.08);
    }

    .stButton > button {
        width: 100%;
        border: none;
        border-radius: 12px;
        padding: 0.65rem 1.2rem;
        color: white;
        font-weight: 700;
        background: linear-gradient(90deg, #087e8b, #0b3b60);
        box-shadow: 0 6px 16px rgba(8, 126, 139, 0.22);
        transition: transform 0.2s ease, box-shadow 0.2s ease;
    }

    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 9px 22px rgba(8, 126, 139, 0.30);
    }

    .stTextInput input,
    .stNumberInput input {
        border-radius: 10px;
    }

    .stSubheader {
        color: #0b3b60;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="bank-hero">
        <h1>🏦 RK Bank</h1>
        <p>Simple, secure banking at your fingertips.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

menu = st.sidebar.selectbox("Choose Action ", ["Create Account", "Deposit", "Withdraw", "Show Details", "Update Info", "Delete Account"])

if menu == "Create Account":
    st.subheader("Create New Account")
    name = st.text_input("Your Name")
    age = st.number_input("Your Age", min_value=0, step=1)
    email = st.text_input("Your Email")
    pin = st.text_input("4-digit PIN", type="password")
    
    if st.button("Create"):
        if name and email and pin:
            user, msg = Bank.create_account(name, int(age), email, int(pin))
            st.success(msg)
            if user:
                st.info(f"Your Account Number: {user['accountNo.']}")
        else:
            st.warning("Fill all fields")

elif menu == "Deposit":
    st.subheader("Deposit Money")
    acc_no = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")
    amount = st.number_input("Amount", min_value=1)
    
    if st.button("Deposit"):
        success, msg = Bank.deposit(acc_no, int(pin), int(amount))
        st.success(msg) if success else st.error(msg)

elif menu == "Withdraw":
    st.subheader("Withdraw Money")
    acc_no = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")
    amount = st.number_input("Amount", min_value=1)
    
    if st.button("Withdraw"):
        success, msg = Bank.withdraw(acc_no, int(pin), int(amount))
        st.success(msg) if success else st.error(msg)

elif menu == "Show Details":
    st.subheader("Account Details")
    acc_no = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")

    if st.button("Show"):
        user = Bank.find_user(acc_no, int(pin))
        if user:
            st.json(user)
        else:
            st.error("No account found")

elif menu == "Update Info":
    st.subheader("Update Your Info")
    acc_no = st.text_input("Account Number")
    pin = st.text_input("Current PIN", type="password")
    
    name = st.text_input("New Name (Optional)")
    email = st.text_input("New Email (Optional)")
    new_pin = st.text_input("New PIN (Optional)")

    if st.button("Update"):
        success, msg = Bank.update_user(acc_no, int(pin), name, email, new_pin)
        st.success(msg) if success else st.error(msg)

elif menu == "Delete Account":
    st.subheader("Delete Account")
    acc_no = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")

    if st.button("Delete"):
        success, msg = Bank.delete_user(acc_no, int(pin))
        st.success(msg) if success else st.error(msg)