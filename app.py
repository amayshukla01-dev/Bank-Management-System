import streamlit as st
import datetime

# ==========================================
# 1. PAGE CONFIG & LOGO
# ==========================================
st.set_page_config(page_title="Apex Trust Bank", page_icon="🏦", layout="wide")

# Bright Gold SVG Logo (Optimized for Dark Backgrounds)
bank_logo_svg = """
<svg width="60" height="60" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
    <path d="M3 21H21V19H3V21ZM5 17H7V10H5V17ZM11 17H13V10H11V17ZM17 17H19V10H17V17ZM2 9L12 2L22 9H20V10H18V9H6V10H4V9H2Z" fill="#FBBF24"/>
</svg>
"""

# ==========================================
# 2. CUSTOM DARK THEME (CSS)
# ==========================================
st.markdown("""
<style>
    /* Hide default streamlit menu/footer for a clean app feel */
    #MainMenu, footer, header {visibility: hidden;}

    /* --- GLOBAL DARK BACKGROUND --- */
    .stApp {
        background-color: #0F172A !important; /* Deep Midnight Slate */
        color: #F1F5F9 !important;
    }

    /* --- SIDEBAR --- */
    section[data-testid="stSidebar"] {
        background-color: #020617 !important; /* Darkest Slate */
        border-right: 1px solid #1E293B;
    }
    section[data-testid="stSidebar"] * {
        color: #E2E8F0 !important;
    }
    section[data-testid="stSidebar"] div[data-baseweb="select"] > div {
        background-color: #1E293B !important;
        border: 1px solid #FBBF24 !important;
        border-radius: 8px !important;
    }
    
    /* --- TYPOGRAPHY (Ensuring perfect visibility) --- */
    h1, h2, h3, h4, h5, h6, p, span, label, .stMarkdown {
        color: #F8FAFC !important;
    }
    .stMarkdown p, .stMarkdown li {
        color: #CBD5E1 !important;
    }

    /* --- INPUTS (Number, Select, Text) --- */
    .stNumberInput input, .stTextInput input, 
    div[data-baseweb="select"] > div {
        background-color: #1E293B !important;
        color: #F8FAFC !important;
        border: 1px solid #334155 !important;
        border-radius: 8px !important;
    }
    div[data-baseweb="select"] input {
        color: #F8FAFC !important;
    }
    /* Dropdown menus */
    div[data-baseweb="popover"] {
        background-color: #1E293B !important;
        border: 1px solid #334155 !important;
    }
    div[data-baseweb="menu"] li {
        background-color: #1E293B !important;
        color: #F8FAFC !important;
    }
    div[data-baseweb="menu"] li:hover {
        background-color: #334155 !important;
    }

    /* --- METRICS (Balance Display) --- */
    div[data-testid="stMetric"] {
        background-color: #1E293B;
        border: 1px solid #334155;
        border-left: 5px solid #FBBF24; /* Gold accent border */
        border-radius: 12px;
        padding: 20px;
        box-shadow: 0 4px 10px rgba(0,0,0,0.3);
    }
    div[data-testid="stMetricValue"] {
        color: #FBBF24 !important; /* Bright Gold for the numbers */
        font-size: 2.4rem !important;
        font-weight: 800 !important;
    }
    div[data-testid="stMetricLabel"] {
        color: #94A3B8 !important;
        font-weight: 600 !important;
        text-transform: uppercase;
        font-size: 0.85rem !important;
    }

    /* --- BUTTONS (Gold Gradient) --- */
    .stButton>button {
        background: linear-gradient(135deg, #FBBF24 0%, #D97706 100%);
        color: #0F172A !important;
        border: none;
        border-radius: 8px;
        font-weight: 700;
        padding: 0.6rem 1rem;
        transition: all 0.3s ease;
        width: 100%;
        box-shadow: 0 4px 10px rgba(251, 191, 36, 0.2);
    }
    .stButton>button:hover {
        background: linear-gradient(135deg, #FCD34D 0%, #F59E0B 100%);
        transform: translateY(-2px);
        box-shadow: 0 6px 15px rgba(251, 191, 36, 0.4);
    }
    .stButton>button:active {
        transform: translateY(0);
    }

    /* --- MAIN HEADER --- */
    .bank-header {
        background: linear-gradient(135deg, #1E293B 0%, #0F172A 100%);
        color: white;
        padding: 25px 30px;
        border-radius: 16px;
        margin-bottom: 25px;
        display: flex;
        align-items: center;
        justify-content: space-between;
        border: 1px solid #334155;
        box-shadow: 0 10px 25px rgba(0,0,0,0.3);
    }
    .bank-header h1 {
        margin: 0;
        font-size: 2.2rem;
        font-weight: 800;
        color: #F8FAFC !important;
    }
    .bank-header p {
        margin: 0;
        color: #FBBF24 !important;
        font-size: 1rem;
        font-weight: 600;
        letter-spacing: 1.5px;
    }

    /* --- TRANSACTION HISTORY CARD --- */
    .transaction-card {
        background-color: #1E293B;
        padding: 25px;
        border-radius: 12px;
        border: 1px solid #334155;
        box-shadow: 0 4px 10px rgba(0,0,0,0.2);
        margin-top: 10px;
    }
    .transaction-item {
        padding: 12px 0;
        border-bottom: 1px solid #334155;
        color: #E2E8F0;
        font-weight: 500;
        font-size: 0.95rem;
    }
    .transaction-item:last-child {
        border-bottom: none;
    }

    /* --- ALERTS (Success/Error) --- */
    .stAlert {
        background-color: #1E293B !important;
        border: 1px solid #334155 !important;
        color: #F8FAFC !important;
        border-radius: 8px !important;
    }
    
    /* Divider */
    hr {
        border-color: #334155 !important;
    }
</style>
""", unsafe_allow_html=True)


# ==========================================
# 3. BANK ACCOUNT CLASS
# ==========================================
class BankAccount:
    def __init__(self, accountholdername, accountnumber, accounttype, initialbalance):
        self.accountholdername = accountholdername
        self.accountnumber = accountnumber
        self.accounttype = accounttype
        self.__initialbalance = initialbalance
        self.transactions = []

    def display_details(self):
        return f"{self.accountholdername} | A/C: {self.accountnumber} | {self.accounttype}"

    def get_balance__(self):
        return self.__initialbalance

    def deposit_money(self, amount):
        self.__initialbalance += amount
        self.transactions.append(f"Deposit: +₹{amount:,.2f}")
        return self.__initialbalance
    
    def transfer_money(self, receiver, amount):
        if self.__initialbalance >= amount:
            self.__initialbalance -= amount
            receiver.__initialbalance += amount
            self.transactions.append(f"Transfer to {receiver.accountholdername}: -₹{amount:,.2f}")
            receiver.transactions.append(f"Received from {self.accountholdername}: +₹{amount:,.2f}")
            return self.__initialbalance, receiver.__initialbalance, "Transfer successful!"
        else:
            return self.__initialbalance, receiver.__initialbalance, "Insufficient funds for transfer."

    def withdraw_money(self, amount):
        if amount <= 0:
            return self.__initialbalance, "Enter a valid positive number."
        
        if self.__initialbalance >= amount:
            self.__initialbalance -= amount
            self.transactions.append(f"Withdrawal: -₹{amount:,.2f}")
            return self.__initialbalance, "Transaction successful."
        else:
            return self.__initialbalance, "Withdrawal exceeds your current balance."

# ==========================================
# 4. STREAMLIT UI & STATE MANAGEMENT
# ==========================================

# Initialize accounts in session state
if 'accounts' not in st.session_state:
    st.session_state.accounts = {
        "Amay Shukla": BankAccount("Amay Shukla", 41548674175, "Saving Account", 50000),
        "Abhishek Pandey": BankAccount("Abhishek Pandey", 7565054575456, "Current Account", 90000),
        "Narendra Damodar Das Modi": BankAccount("Narendra Damodar Das Modi", 400400400400, "Saving Account", 10000)
    }

# --- SIDEBAR (Navigation & Account Selection) ---
with st.sidebar:
    st.markdown(bank_logo_svg, unsafe_allow_html=True)
    st.markdown("### <span style='color:#FBBF24; font-weight:bold;'>APEX TRUST</span> <span style='color:white;'>BANK</span>", unsafe_allow_html=True)
    st.markdown("---")
    
    st.markdown("#### 👤 Select Account")
    account_names = list(st.session_state.accounts.keys())
    selected_name = st.selectbox("Choose Profile", account_names, label_visibility="collapsed")
    current_account = st.session_state.accounts[selected_name]
    
    st.markdown("---")
    st.markdown(f"**Account Type:** {current_account.accounttype}")
    st.markdown(f"**A/C Number:** `{current_account.accountnumber}`")
    st.markdown("---")
    
    # Current Date/Time
    now = datetime.datetime.now()
    st.markdown(f"<p style='color:#94A3B8; font-size:0.8rem;'>Last login: {now.strftime('%b %d, %Y | %I:%M %p')}</p>", unsafe_allow_html=True)


# --- MAIN DASHBOARD ---
# Custom Header
st.markdown(f"""
<div class="bank-header">
    <div>
        <h1>Welcome, {current_account.accountholdername.split()[0]}</h1>
        <p>SECURE DIGITAL BANKING PORTAL</p>
    </div>
</div>
""", unsafe_allow_html=True)

# Balance Metric
st.metric(label="Total Available Balance", value=f"₹ {current_account.get_balance__():,.2f}")

st.markdown("<br>", unsafe_allow_html=True)

# --- ACTION PANELS ---
dep_col, wth_col, tr_col = st.columns(3)

# DEPOSIT
with dep_col:
    st.markdown("##### 💰 Deposit Funds")
    dep_amt = st.number_input("Amount (₹)", min_value=0, step=100, key="dep_amt")
    if st.button("Deposit Money", key="btn_dep"):
        if dep_amt > 0:
            current_account.deposit_money(dep_amt)
            st.success(f"Successfully deposited ₹{dep_amt:,.2f}")
            st.rerun()
        else:
            st.error("Enter a valid amount.")

# WITHDRAW
with wth_col:
    st.markdown("##### 💸 Withdraw Funds")
    wth_amt = st.number_input("Amount (₹)", min_value=0, step=100, key="wth_amt")
    if st.button("Withdraw Money", key="btn_wth"):
        new_bal, message = current_account.withdraw_money(wth_amt)
        if "successful" in message:
            st.success(message)
            st.rerun()
        else:
            st.error(message)

# TRANSFER
with tr_col:
    st.markdown("##### 🔄 Transfer Funds")
    receiver_options = [name for name in account_names if name != selected_name]
    rec_name = st.selectbox("Select Receiver", receiver_options, key="rec_name")
    tr_amt = st.number_input("Amount (₹)", min_value=0, step=100, key="tr_amt")
    
    if st.button("Transfer Money", key="btn_tr"):
        if tr_amt > 0:
            rec_account = st.session_state.accounts[rec_name]
            bal_s, bal_r, message = current_account.transfer_money(rec_account, tr_amt)
            if "successful" in message:
                st.success(message)
                st.rerun()
            else:
                st.error(message)
        else:
            st.error("Enter a valid amount.")

st.markdown("<br>", unsafe_allow_html=True)

# --- TRANSACTION HISTORY ---
st.markdown("### 📜 Recent Transaction History")
with st.container():
    st.markdown('<div class="transaction-card">', unsafe_allow_html=True)
    if current_account.transactions:
        for transaction in reversed(current_account.transactions[-10:]): # Show last 10
            st.markdown(f'<div class="transaction-item">• {transaction}</div>', unsafe_allow_html=True)
    else:
        st.info("No transactions recorded yet for this account.")
    st.markdown('</div>', unsafe_allow_html=True)