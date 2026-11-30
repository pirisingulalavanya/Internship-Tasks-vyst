#Streamlit web interface for the Bank Management System (dark neon theme).
#Run with:  streamlit run app.py
#Uses the same Bank logic and JSON storage as the command-line version.

import pandas as pd
import streamlit as st

from bank import Bank
from exceptions import BankError

CURRENCY = "₹"

st.set_page_config(page_title="Bank Management System", page_icon="🏛️")

# ------------------------------------------------------------------ styling
CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;600;800&display=swap');

html, body, [class*="css"], .stApp {font-family: 'JetBrains Mono', monospace;}
.stApp {
    background:
        radial-gradient(ellipse at 85% 105%, rgba(109,40,217,.45), transparent 55%),
        radial-gradient(ellipse at 10% 110%, rgba(14,116,144,.30), transparent 50%),
        #060a18;
}
header[data-testid="stHeader"] {background: transparent;}
.block-container {max-width: 1100px; padding-top: 2rem;}

/* ---------- hero header ---------- */
.hero {display:flex; align-items:center; justify-content:space-between;
       gap:16px; padding-bottom:14px; margin-bottom:22px;
       border-bottom:3px solid; border-image: linear-gradient(90deg,#22d3ee,#a855f7) 1;}
.hero-left {display:flex; align-items:center; gap:18px;}
.hero-icon {font-size:3.4rem; filter: drop-shadow(0 0 12px #22d3ee);}
.hero-title {font-size:2.3rem; font-weight:800; margin:0; line-height:1.1;
    background: linear-gradient(90deg,#ffffff,#67e8f9);
    -webkit-background-clip:text; background-clip:text; color:transparent;}
.hero-sub {color:#a5b4fc; font-size:.95rem; margin-top:6px;}
.badge {border:1.5px solid #3b82f6; border-radius:14px; padding:10px 16px;
        background:#0d1230; display:flex; align-items:center; gap:12px;
        box-shadow:0 0 18px rgba(59,130,246,.25);}
.badge-icon {font-size:2.2rem;}
.badge-title {font-weight:800; color:#fff;}
.badge-sub {font-size:.75rem; color:#93c5fd;}

/* ---------- menu card (bordered container) ---------- */
div[data-testid="stVerticalBlockBorderWrapper"] {
    border:1.5px solid #3b82f6 !important; border-radius:16px !important;
    background: rgba(13,18,48,.75); box-shadow:0 0 22px rgba(59,130,246,.22);}
.menu-title {background:linear-gradient(90deg,#1e3a8a,#6d28d9); color:#facc15;
    text-align:center; font-weight:800; letter-spacing:2px; font-size:1.25rem;
    padding:10px; border-radius:10px; margin-bottom:6px;}

div.stButton > button {
    width:100%; justify-content:flex-start; text-align:left;
    background:#0b1228; color:#e6f1ff; border:1px solid #1e3a8a;
    border-radius:10px; padding:.5rem 1rem; font-family:inherit; font-size:1.02rem;}
div.stButton > button > div {justify-content:flex-start; width:100%;}
div.stButton > button p {text-align:left; margin:0;}
div.stButton > button:hover {border-color:#22d3ee; color:#22d3ee; background:#0e1a3d;}
div.stButton > button[kind="primary"],
div.stButton > button[data-testid="stBaseButton-primary"] {
    background:linear-gradient(90deg,#0e7490,#6d28d9); border-color:#22d3ee; color:#fff;
    box-shadow:0 0 14px rgba(34,211,238,.45);}

/* ---------- features card ---------- */
.features {border:1.5px solid #a855f7; border-radius:16px; background:rgba(13,18,48,.75);
           padding:14px 18px; box-shadow:0 0 22px rgba(168,85,247,.22);}
.features-title {color:#22d3ee; font-weight:800; font-size:1.2rem;
    padding-bottom:10px; margin-bottom:10px; border-bottom:1px solid #3b2a6b;}
.feature {padding:6px 0; color:#e6f1ff; font-size:.98rem;}

/* ---------- prompt line + section ---------- */
.prompt {color:#67e8f9; font-size:1.1rem; margin:16px 4px 6px;}
.prompt .q {color:#facc15;}
.prompt .cursor {display:inline-block; min-width:22px; text-align:center;
    background:#e6f1ff; color:#060a18; font-weight:800; padding:0 6px; margin-left:6px;}
.page-title {font-size:2.2rem; font-weight:800; color:#ffffff; margin:14px 0 10px;}
div[data-testid="stForm"] {border:1.5px solid #1e3a8a; border-radius:14px;
    background:rgba(13,18,48,.6);}
div[data-testid="stFormSubmitButton"] button {
    background:linear-gradient(90deg,#0e7490,#6d28d9); color:#fff;
    border:1px solid #22d3ee; font-weight:800;}

/* ---------- inputs ---------- */
div[data-baseweb="input"] > div, div[data-baseweb="base-input"] {background:#0b1228 !important;}
input {color:#e6f1ff !important;}
label p {color:#9fb4d8 !important;}
</style>
"""

HERO = """
<div class="hero">
  <div class="hero-left">
    <div class="hero-icon">🏛️</div>
    <div>
      <div class="hero-title">Bank Management System</div>
      <div class="hero-sub">A Python Application with JSON Data Persistence</div>
    </div>
  </div>
  <div class="badge">
    <div class="badge-icon">🐍</div>
    <div><div class="badge-title">Python Project</div>
    <div class="badge-sub">Modular | JSON | OOP</div></div>
  </div>
</div>
"""

FEATURES = [
    "Account Creation", "Deposit &amp; Withdrawal", "Balance Enquiry",
    "Transaction History", "JSON-based Data Persistence", "Exception Handling",
    "Modular Code Structure", "Git Repository with README",
]
FEATURES_HTML = (
    '<div class="features"><div class="features-title">⚙️ Project Features</div>'
    + "".join(f'<div class="feature">✅ &nbsp;{f}</div>' for f in FEATURES)
    + "</div>"
)

MENU = {
    1: ("👤", "Create New Account"),
    2: ("🪙", "Deposit Money"),
    3: ("🏧", "Withdraw Money"),
    4: ("🔍", "Balance Enquiry"),
    5: ("📄", "Transaction History"),
    6: ("👥", "View All Accounts"),
    7: ("⏻", "Exit"),
}


@st.cache_resource
def get_bank():
    """Create the Bank once and share it across reruns."""
    return Bank()


def money(value):
    return f"{CURRENCY} {value:,.2f}"


# -------------------------------------------------------------------- pages
def page_create(bank):
    with st.form("create_form"):
        name = st.text_input("Full name")
        pin = st.text_input("Set a 4-digit PIN", type="password", max_chars=4)
        initial = st.number_input("Initial deposit", min_value=0.0, step=100.0,
                                  format="%.2f")
        submitted = st.form_submit_button("Create account")
    if submitted:
        try:
            acc = bank.create_account(name, pin, initial)
            st.success(f"Account created! Your account number is {acc.acc_no}")
            st.warning("Remember your account number and PIN.")
        except BankError as e:
            st.error(str(e))


def page_deposit(bank):
    with st.form("deposit_form"):
        acc_no = st.number_input("Account number", min_value=1, step=1, value=1001)
        amount = st.number_input("Amount", min_value=0.01, step=100.0, format="%.2f")
        submitted = st.form_submit_button("Deposit")
    if submitted:
        try:
            acc = bank.deposit(int(acc_no), amount)
            st.success(f"Deposited {money(amount)}. New balance: {money(acc.balance)}")
        except BankError as e:
            st.error(str(e))


def page_withdraw(bank):
    with st.form("withdraw_form"):
        acc_no = st.number_input("Account number", min_value=1, step=1, value=1001)
        pin = st.text_input("PIN", type="password", max_chars=4)
        amount = st.number_input("Amount", min_value=0.01, step=100.0, format="%.2f")
        submitted = st.form_submit_button("Withdraw")
    if submitted:
        try:
            acc = bank.withdraw(int(acc_no), pin, amount)
            st.success(f"Withdrawn {money(amount)}. New balance: {money(acc.balance)}")
        except BankError as e:
            st.error(str(e))


def page_balance(bank):
    with st.form("balance_form"):
        acc_no = st.number_input("Account number", min_value=1, step=1, value=1001)
        pin = st.text_input("PIN", type="password", max_chars=4)
        submitted = st.form_submit_button("Check balance")
    if submitted:
        try:
            st.metric("Current balance", money(bank.check_balance(int(acc_no), pin)))
        except BankError as e:
            st.error(str(e))


def page_history(bank):
    with st.form("history_form"):
        acc_no = st.number_input("Account number", min_value=1, step=1, value=1001)
        pin = st.text_input("PIN", type="password", max_chars=4)
        last_n = st.number_input("Show last N transactions (0 = all)",
                                 min_value=0, step=1, value=0)
        submitted = st.form_submit_button("Show history")
    if submitted:
        try:
            st.session_state["history"] = bank.transaction_history(
                int(acc_no), pin, int(last_n) or None)
        except BankError as e:
            st.session_state.pop("history", None)
            st.error(str(e))

    records = st.session_state.get("history")
    if records is None:
        return
    if not records:
        st.info("No transactions yet.")
        return
    df = pd.DataFrame(records).rename(columns={
        "id": "#", "time": "Date & Time", "type": "Type",
        "amount": "Amount", "balance_after": "Balance After"})
    df = df[["#", "Date & Time", "Type", "Amount", "Balance After"]]
    st.dataframe(df, hide_index=True)
    st.caption("Balance over time")
    st.line_chart(df.set_index("#")["Balance After"])
    st.download_button("Download as CSV", df.to_csv(index=False),
                       file_name="transactions.csv", mime="text/csv")


def page_all_accounts(bank):
    rows = bank.list_accounts()
    if not rows:
        st.info("No accounts yet. Choose option 1 to create one.")
        return
    df = pd.DataFrame(rows).rename(columns={
        "acc_no": "Account No", "name": "Name", "balance": "Balance",
        "transactions": "Transactions"})
    st.dataframe(df, hide_index=True)
    st.caption(f"Total accounts: {len(rows)}")


def page_exit(bank):
    st.success("Thank you for banking with us. Goodbye! 👋")


PAGES = {1: page_create, 2: page_deposit, 3: page_withdraw, 4: page_balance,
         5: page_history, 6: page_all_accounts, 7: page_exit}


# --------------------------------------------------------------------- main
def show_home():
    """Home screen: main menu + features panel."""
    left, right = st.columns([1.6, 1])
    with left:
        with st.container(border=True):
            st.markdown('<div class="menu-title">=== Main Menu ===</div>',
                        unsafe_allow_html=True)
            for num, (icon, label) in MENU.items():
                if st.button(f"{num}   {icon}  {label}", key=f"menu_{num}"):
                    st.session_state["page"] = num
                    st.session_state.pop("history", None)
                    st.rerun()
    with right:
        st.markdown(FEATURES_HTML, unsafe_allow_html=True)
    st.markdown(
        '<div class="prompt">&gt;_ Enter your choice <span class="q">(1-7)</span>:'
        '<span class="cursor">&nbsp;</span></div>', unsafe_allow_html=True)


def show_page(page, bank):
    """Full-screen page for one menu option, with a back button."""
    if st.button("←  Back to Main Menu", key="back"):
        st.session_state["page"] = None
        st.session_state.pop("history", None)
        st.rerun()
    icon, label = MENU[page]
    st.markdown(f'<div class="page-title">{icon} {label}</div>',
                unsafe_allow_html=True)
    PAGES[page](bank)


def main():
    st.markdown(CSS, unsafe_allow_html=True)
    st.markdown(HERO, unsafe_allow_html=True)

    try:
        bank = get_bank()
    except BankError as e:
        st.error(f"Startup error: {e}")
        st.stop()

    page = st.session_state.get("page")   # None means the home screen
    if page is None:
        show_home()
    else:
        show_page(page, bank)


main()