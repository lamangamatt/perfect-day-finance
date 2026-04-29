import streamlit as st

st.set_page_config(
    page_title="Perfect Day - Wedding Financing",
    page_icon="💒",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;600;700&family=Inter:wght@300;400;500;600;700&display=swap');
    
    .main { background-color: #f8f6f3; }
    
    h1, h2, h3 { font-family: 'Playfair Display', serif !important; color: #1e3a5f; }
    
    .hero-section {
        background: linear-gradient(135deg, #1e3a5f 0%, #2c5282 100%);
        padding: 60px 40px;
        border-radius: 16px;
        color: white;
        text-align: center;
        margin-bottom: 40px;
    }
    
    .hero-section h1 { color: white !important; font-size: 2.5rem; margin-bottom: 10px; }
    .hero-section p { opacity: 0.9; font-size: 1.2rem; }
    
    .stat-box {
        background: white;
        padding: 25px;
        border-radius: 12px;
        text-align: center;
        box-shadow: 0 4px 15px rgba(0,0,0,0.08);
        height: 100%;
    }
    
    .stat-value { font-size: 2rem; font-weight: 700; color: #1e3a5f; }
    .stat-label { color: #666; font-size: 0.9rem; }
    
    .stat-box-gold {
        background: linear-gradient(135deg, #c9a962 0%, #b8993d 100%);
        padding: 25px;
        border-radius: 12px;
        text-align: center;
        color: white;
    }
    
    .stat-box-gold .stat-value { color: white; }
    .stat-box-gold .stat-label { color: rgba(255,255,255,0.9); }
    
    .calc-result {
        background: #e8d5b7;
        padding: 30px;
        border-radius: 12px;
        text-align: center;
        margin: 20px 0;
    }
    
    .result-amount { font-size: 3rem; font-weight: 700; color: #1e3a5f; }
    
    .feature-card {
        background: white;
        padding: 25px;
        border-radius: 12px;
        border-left: 4px solid #c9a962;
        margin-bottom: 15px;
        height: 100%;
    }
    
    .feature-card h4 { color: #1e3a5f; margin-bottom: 10px; }
    .feature-card p { color: #666; margin: 0; }
    
    .step-card {
        background: white;
        padding: 25px;
        border-radius: 12px;
        text-align: center;
        box-shadow: 0 4px 15px rgba(0,0,0,0.05);
        height: 100%;
    }
    
    .step-icon { font-size: 2.5rem; margin-bottom: 10px; }
    
    .info-box {
        background: #e8f4fd;
        border-left: 4px solid #1e3a5f;
        padding: 20px;
        border-radius: 0 8px 8px 0;
        margin: 20px 0;
    }
    
    .warning-box {
        background: #fff8e6;
        border-left: 4px solid #c9a962;
        padding: 20px;
        border-radius: 0 8px 8px 0;
        margin: 20px 0;
    }
    
    .comparison-table {
        background: white;
        border-radius: 12px;
        overflow: hidden;
        box-shadow: 0 4px 15px rgba(0,0,0,0.08);
    }
    
    .guarantor-box {
        background: linear-gradient(135deg, #1e3a5f 0%, #2c5282 100%);
        padding: 30px;
        border-radius: 12px;
        color: white;
        margin: 20px 0;
    }
    
    .guarantor-box h3 { color: #c9a962 !important; }
    
    .stButton > button {
        background-color: #1e3a5f !important;
        color: white !important;
        border: none !important;
        padding: 12px 30px !important;
        border-radius: 8px !important;
        font-weight: 600 !important;
    }
    
    .stButton > button:hover {
        background-color: #2c5282 !important;
    }
    
    div[data-testid="stImage"] > img {
        border-radius: 12px;
        max-width: 100px;
    }
    
    .market-stat {
        text-align: center;
        padding: 20px;
    }
    
    .market-stat .big-number {
        font-size: 3rem;
        font-weight: 700;
        color: #1e3a5f;
        font-family: 'Playfair Display', serif;
    }
    
    .testimonial {
        background: white;
        padding: 25px;
        border-radius: 12px;
        font-style: italic;
        color: #555;
        position: relative;
    }
    
    .testimonial::before {
        content: '"';
        font-size: 4rem;
        color: #c9a962;
        position: absolute;
        top: -10px;
        left: 10px;
        font-family: Georgia, serif;
    }
</style>
""", unsafe_allow_html=True)

def calculate_payment(principal, annual_rate, years):
    monthly_rate = annual_rate / 100 / 12
    num_payments = years * 12
    if monthly_rate == 0:
        return principal / num_payments
    payment = principal * (monthly_rate * (1 + monthly_rate)**num_payments) / ((1 + monthly_rate)**num_payments - 1)
    return round(payment)

# Navigation
page = st.sidebar.radio("", ["🏠 Home", "💰 Calculator", "📝 Apply", "❓ How It Works", "👨‍👩‍👧‍👦 About Guarantors"], label_visibility="collapsed")

# Header with logo
col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    try:
        st.image("logo.png", width=100)
    except:
        st.markdown("<div style='font-size: 4rem; text-align: center;'>💒</div>", unsafe_allow_html=True)
    st.markdown("<h1 style='text-align: center; margin-top: -10px;'>Perfect Day</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; color: #666;'>Wedding Financing Made Beautiful</p>", unsafe_allow_html=True)

st.markdown("---")

# ============ HOME PAGE ============
if page == "🏠 Home":
    # Hero
    st.markdown("""
    <div class="hero-section">
        <h1>Your Dream Wedding, Affordable Payments</h1>
        <p>Financing designed for couples, backed by family, with payments that fit your life.</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Key Stats
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown("""
        <div class="stat-box">
            <div class="stat-value">Prime + 2%</div>
            <div class="stat-label">Interest Rate</div>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown("""
        <div class="stat-box">
            <div class="stat-value">20 Years</div>
            <div class="stat-label">Loan Term</div>
        </div>
        """, unsafe_allow_html=True)
    with col3:
        st.markdown("""
        <div class="stat-box">
            <div class="stat-value">$0</div>
            <div class="stat-label">Prepayment Penalty</div>
        </div>
        """, unsafe_allow_html=True)
    with col4:
        st.markdown("""
        <div class="stat-box-gold">
            <div class="stat-value">$299</div>
            <div class="stat-label">Monthly for $30K</div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # The Problem
    st.subheader("💔 The Wedding Financing Problem")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("""
        <div class="market-stat">
            <div class="big-number">$35K</div>
            <p>Average U.S. wedding cost</p>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown("""
        <div class="market-stat">
            <div class="big-number">2.5M</div>
            <p>Weddings per year in the U.S.</p>
        </div>
        """, unsafe_allow_html=True)
    with col3:
        st.markdown("""
        <div class="market-stat">
            <div class="big-number">40%</div>
            <p>Of couples finance their wedding</p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("""
    <div class="warning-box">
        <strong>The current options aren't great:</strong>
        <ul>
            <li><strong>Credit Cards:</strong> 22%+ APR leads to a debt spiral</li>
            <li><strong>Personal Loans:</strong> Short 3-7 year terms mean high monthly payments</li>
            <li><strong>Family Loans:</strong> Informal arrangements can strain relationships</li>
            <li><strong>401k Loans:</strong> Risk your retirement with penalties</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)
    
    # The Solution
    st.subheader("💍 The Perfect Day Solution")
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
        <div class="feature-card">
            <h4>🏠 Family-Backed Security</h4>
            <p>Our guarantor model keeps rates low while giving families a structured way to support their children's wedding. Two guarantors (typically parents from both sides) provide the security that lets us offer better terms.</p>
        </div>
        """, unsafe_allow_html=True)
        st.markdown("""
        <div class="feature-card">
            <h4>💰 Truly Affordable Payments</h4>
            <p>20-year terms mean payments that actually fit a young couple's budget. A $30,000 loan is just $299/month — less than many car payments. And there's never a penalty to pay off early as your income grows.</p>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown("""
        <div class="feature-card">
            <h4>📋 Transparent, Honest Terms</h4>
            <p>No hidden fees, no surprises. Just a simple $499 origination fee and competitive rates tied to Prime. You'll always know exactly what you're paying and why.</p>
        </div>
        """, unsafe_allow_html=True)
        st.markdown("""
        <div class="feature-card">
            <h4>📈 Build Your Credit Together</h4>
            <p>Start your marriage building credit as a team. On-time payments are reported to all three bureaus, helping you qualify for a mortgage and other goals down the road.</p>
        </div>
        """, unsafe_allow_html=True)
    
    # Comparison
    st.subheader("📊 How We Compare")
    
    comparison_data = {
        "": ["Credit Card", "Personal Loan", "Perfect Day"],
        "Typical Rate": ["22%+ APR", "12-18% APR", "~10.5% APR"],
        "Term": ["Revolving", "3-7 years", "20 years"],
        "$30K Payment": ["$750+/mo min", ["$405/mo (10yr)", "$580/mo (5yr)"], "$299/mo"],
        "Prepay Penalty": ["None", "Sometimes", "Never"]
    }
    
    st.markdown("""
    | | Credit Card | Personal Loan | **Perfect Day** |
    |---|---|---|---|
    | **Typical Rate** | 22%+ APR | 12-18% APR | **~10.5% APR** |
    | **Term** | Revolving | 3-7 years | **20 years** |
    | **$30K Payment** | $750+/mo min | $405-580/mo | **$299/mo** |
    | **Prepay Penalty** | None | Sometimes | **Never** |
    """)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # CTA
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown("""
        <div style="background: linear-gradient(135deg, #1e3a5f 0%, #2c5282 100%); padding: 40px; border-radius: 16px; text-align: center; color: white;">
            <h3 style="color: #c9a962 !important; margin-bottom: 15px;">Ready to Get Started?</h3>
            <p style="opacity: 0.9; margin-bottom: 20px;">Check your rate in minutes with no impact to your credit score.</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Check Your Rate →", use_container_width=True, key="home_cta"):
            st.session_state.nav_to = "apply"
            st.rerun()

# ============ CALCULATOR ============
elif page == "💰 Calculator":
    st.header("💰 Payment Calculator")
    st.write("See your estimated monthly payment in seconds — no credit check required.")
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.markdown("#### Loan Details")
        loan_amount = st.slider("How much do you need?", 10000, 50000, 30000, 1000, format="$%d")
        
        credit_score = st.selectbox("Your estimated credit score", 
            ["Excellent (720+)", "Good (680-719)", "Fair (640-679)"],
            help="This helps us estimate your rate. We'll verify during the application.")
        
        rates = {"Excellent (720+)": 9.5, "Good (680-719)": 10.5, "Fair (640-679)": 11.5}
        rate = rates[credit_score]
        
        monthly = calculate_payment(loan_amount, rate, 20)
        total_interest = (monthly * 240) - loan_amount
    
    with col2:
        st.markdown("#### Your Estimate")
        st.markdown(f"""
        <div class="calc-result">
            <p style="color: #666; margin-bottom: 5px;">Estimated Monthly Payment</p>
            <div class="result-amount">${monthly:,}/mo</div>
            <p style="color: #666; margin-top: 10px;">20-year term at {rate}% APR*</p>
        </div>
        """, unsafe_allow_html=True)
        
        col_a, col_b = st.columns(2)
        with col_a:
            st.metric("Loan Amount", f"${loan_amount:,}")
            st.metric("Origination Fee", "$499")
        with col_b:
            st.metric("Total Interest", f"${total_interest:,.0f}")
            st.metric("Total Cost", f"${loan_amount + total_interest + 499:,.0f}")
    
    st.markdown("""
    <div class="info-box">
        <strong>💡 Good to know:</strong> With no prepayment penalty, you can pay off your loan early as your income grows. 
        Many couples pay off their wedding loan in 7-10 years while enjoying the flexibility of low required payments.
    </div>
    """, unsafe_allow_html=True)
    
    if st.button("Apply Now →", use_container_width=True):
        st.session_state.calc_loan_amount = loan_amount
        st.session_state.step = 1
        st.rerun()
    
    st.caption("*Rate shown is an estimate based on current Prime Rate of 8.5%. Your actual rate will depend on credit history, income, and guarantor qualifications. All loans subject to approval.")

# ============ APPLY ============
elif page == "📝 Apply":
    st.header("📝 Start Your Application")
    st.write("Takes about 15 minutes. No impact to your credit score until final approval.")
    
    # Initialize step
    if 'step' not in st.session_state:
        st.session_state.step = 1
    
    # Progress
    steps = ["Wedding", "About You", "Finances", "Guarantors", "Review"]
    cols = st.columns(5)
    for i, (col, step_name) in enumerate(zip(cols, steps)):
        with col:
            if i + 1 < st.session_state.step:
                st.markdown(f"<div style='text-align:center'><span style='background:#27ae60;color:white;padding:10px 14px;border-radius:50%;font-weight:bold;'>✓</span><br><small style='color:#27ae60;'>{step_name}</small></div>", unsafe_allow_html=True)
            elif i + 1 == st.session_state.step:
                st.markdown(f"<div style='text-align:center'><span style='background:#1e3a5f;color:white;padding:10px 14px;border-radius:50%;font-weight:bold;'>{i+1}</span><br><small><strong>{step_name}</strong></small></div>", unsafe_allow_html=True)
            else:
                st.markdown(f"<div style='text-align:center'><span style='background:#e0e0e0;color:#999;padding:10px 14px;border-radius:50%;'>{i+1}</span><br><small style='color:#999;'>{step_name}</small></div>", unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Step 1: Wedding Details
    if st.session_state.step == 1:
        st.subheader("💒 Tell Us About Your Wedding")
        st.write("Let's start with the basics about your upcoming celebration.")
        
        loan_amount = st.selectbox("How much financing do you need?", 
            ["$10,000", "$15,000", "$20,000", "$25,000", "$30,000", "$35,000", "$40,000", "$45,000", "$50,000"],
            index=4,
            help="This is the total amount you'd like to borrow. You can use it for venue, catering, photography, or any wedding-related expenses.")
        
        col1, col2 = st.columns(2)
        with col1:
            wedding_date = st.date_input("Wedding Date", help="Must be within the next 18 months")
        with col2:
            guest_count = st.selectbox("Estimated Guest Count", 
                ["Under 50", "50-100", "100-150", "150-200", "200+"])
        
        venue = st.text_input("Wedding Venue (if known)", placeholder="e.g., The Grand Ballroom, Salt Lake City",
            help="Optional — helps us understand your wedding plans")
        
        venue_booked = st.radio("Have you booked your venue?", ["Yes", "No, still looking", "No venue needed"])
        
        how_heard = st.selectbox("How did you hear about Perfect Day?",
            ["", "Wedding Planner", "Venue Recommendation", "The Knot / WeddingWire", "Online Search", "Social Media", "Friend or Family", "Other"])
        
        if st.button("Continue →", use_container_width=True):
            st.session_state.step = 2
            st.session_state.loan_amount = loan_amount
            st.session_state.wedding_date = wedding_date
            st.rerun()
    
    # Step 2: Couple Info
    elif st.session_state.step == 2:
        st.subheader("💑 Tell Us About You")
        st.write("We need some basic information about both partners applying for the loan.")
        
        st.markdown("#### Partner 1 (Primary Borrower)")
        st.caption("This person will be the primary contact and first name on the loan.")
        
        col1, col2 = st.columns(2)
        with col1:
            p1_first = st.text_input("First Name", key="p1_first", placeholder="Sarah")
            p1_email = st.text_input("Email", key="p1_email", placeholder="sarah@email.com")
            p1_dob = st.date_input("Date of Birth", key="p1_dob", min_value=None)
        with col2:
            p1_last = st.text_input("Last Name", key="p1_last", placeholder="Johnson")
            p1_phone = st.text_input("Phone", key="p1_phone", placeholder="(801) 555-1234")
            p1_ssn = st.text_input("Last 4 of SSN", key="p1_ssn", placeholder="1234", max_chars=4,
                help="For identity verification only — we use bank-level encryption")
        
        p1_address = st.text_input("Current Address", key="p1_addr", placeholder="123 Main St, Salt Lake City, UT 84101")
        
        col1, col2 = st.columns(2)
        with col1:
            p1_residence = st.selectbox("Housing Status", ["Rent", "Own", "Live with Family", "Other"], key="p1_res")
        with col2:
            p1_years_at_address = st.selectbox("Time at Current Address", ["Less than 1 year", "1-2 years", "2-5 years", "5+ years"], key="p1_time")
        
        st.markdown("---")
        st.markdown("#### Partner 2")
        
        col1, col2 = st.columns(2)
        with col1:
            p2_first = st.text_input("First Name", key="p2_first", placeholder="Michael")
            p2_email = st.text_input("Email", key="p2_email", placeholder="michael@email.com")
        with col2:
            p2_last = st.text_input("Last Name", key="p2_last", placeholder="Chen")
            p2_phone = st.text_input("Phone", key="p2_phone", placeholder="(801) 555-5678")
        
        col1, col2 = st.columns(2)
        with col1:
            if st.button("← Back", use_container_width=True):
                st.session_state.step = 1
                st.rerun()
        with col2:
            if st.button("Continue →", use_container_width=True, key="next2"):
                st.session_state.step = 3
                st.session_state.p1_name = f"{p1_first} {p1_last}"
                st.session_state.p2_name = f"{p2_first} {p2_last}"
                st.rerun()
    
    # Step 3: Financial
    elif st.session_state.step == 3:
        st.subheader("💰 Financial Information")
        st.write("Help us understand your financial situation. This information is kept strictly confidential.")
        
        st.markdown("#### Partner 1 Employment & Income")
        
        col1, col2 = st.columns(2)
        with col1:
            p1_employer = st.text_input("Employer", key="p1_emp", placeholder="Company name")
            p1_income = st.number_input("Annual Gross Income ($)", key="p1_inc", value=52000, step=1000,
                help="Before taxes — your total yearly salary or wages")
        with col2:
            p1_title = st.text_input("Job Title", key="p1_title", placeholder="Your position")
            p1_years = st.selectbox("Time at Current Employer", 
                ["Less than 1 year", "1-2 years", "2-5 years", "5+ years"], key="p1_tenure")
        
        st.markdown("---")
        st.markdown("#### Partner 2 Employment & Income")
        
        col1, col2 = st.columns(2)
        with col1:
            p2_employer = st.text_input("Employer", key="p2_emp", placeholder="Company name")
        with col2:
            p2_income = st.number_input("Annual Gross Income ($)", key="p2_inc", value=48000, step=1000)
        
        st.markdown("---")
        st.markdown("#### Monthly Obligations")
        
        col1, col2 = st.columns(2)
        with col1:
            rent = st.number_input("Monthly Rent/Mortgage ($)", value=1500, step=100, key="rent")
            car_payment = st.number_input("Car Payments ($)", value=400, step=50, key="car")
        with col2:
            student_loans = st.number_input("Student Loan Payments ($)", value=300, step=50, key="student")
            other_debt = st.number_input("Other Monthly Debt ($)", value=0, step=50, key="other",
                help="Credit cards, personal loans, etc.")
        
        total_debt = rent + car_payment + student_loans + other_debt
        combined_income = p1_income + p2_income
        monthly_income = combined_income / 12
        dti = (total_debt / monthly_income * 100) if monthly_income > 0 else 0
        
        st.markdown(f"""
        <div class="info-box">
            <strong>Your Numbers:</strong><br>
            Combined Annual Income: <strong>${combined_income:,}</strong><br>
            Monthly Debt Payments: <strong>${total_debt:,}</strong><br>
            Debt-to-Income Ratio: <strong>{dti:.1f}%</strong> {'✅' if dti <= 45 else '⚠️'}
        </div>
        """, unsafe_allow_html=True)
        
        credit_score = st.selectbox("Estimated Credit Score (Primary Borrower)", 
            ["Excellent (720+)", "Good (680-719)", "Fair (640-679)", "Below 640"],
            help="Don't know? That's okay — we'll pull your actual score with your permission.")
        
        col1, col2 = st.columns(2)
        with col1:
            if st.button("← Back", use_container_width=True, key="back3"):
                st.session_state.step = 2
                st.rerun()
        with col2:
            if st.button("Continue →", use_container_width=True, key="next3"):
                st.session_state.step = 4
                st.session_state.combined_income = combined_income
                st.session_state.credit_score = credit_score
                st.rerun()
    
    # Step 4: Guarantors
    elif st.session_state.step == 4:
        st.subheader("👨‍👩‍👧‍👦 Your Guarantors")
        
        st.markdown("""
        <div class="guarantor-box">
            <h3>Why Guarantors?</h3>
            <p>Our guarantor model is what allows us to offer lower rates and longer terms than other lenders. 
            By having two family members (typically parents from both sides) co-sign, we can offer you rates 
            that are 5-10% lower than credit cards.</p>
            <p style="margin-top: 15px;"><strong>What guarantors commit to:</strong> If you're unable to make payments, 
            your guarantors agree to step in. This rarely happens — but having this safety net lets us 
            approve more couples at better rates.</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.write("We'll send each guarantor an email invitation to complete their portion (takes about 10 minutes).")
        
        st.markdown("#### Guarantor 1")
        col1, col2 = st.columns(2)
        with col1:
            g1_name = st.text_input("Full Name", key="g1_name", placeholder="Robert Johnson")
            g1_email = st.text_input("Email", key="g1_email", placeholder="robert@email.com")
        with col2:
            g1_rel = st.selectbox("Relationship to You", 
                ["Father of Partner 1", "Mother of Partner 1", "Father of Partner 2", "Mother of Partner 2", 
                 "Stepparent", "Grandparent", "Other Family Member"], key="g1_rel")
            g1_phone = st.text_input("Phone", key="g1_phone", placeholder="(801) 555-9999")
        
        st.markdown("---")
        st.markdown("#### Guarantor 2")
        st.caption("Ideally from the other partner's family")
        
        col1, col2 = st.columns(2)
        with col1:
            g2_name = st.text_input("Full Name", key="g2_name", placeholder="Linda Chen")
            g2_email = st.text_input("Email", key="g2_email", placeholder="linda@email.com")
        with col2:
            g2_rel = st.selectbox("Relationship to You",
                ["Father of Partner 1", "Mother of Partner 1", "Father of Partner 2", "Mother of Partner 2",
                 "Stepparent", "Grandparent", "Other Family Member"], key="g2_rel")
            g2_phone = st.text_input("Phone", key="g2_phone", placeholder="(801) 555-8888")
        
        st.markdown("""
        <div class="info-box">
            <strong>💡 Tip:</strong> Have you talked to your guarantors yet? We recommend having a conversation 
            with them before submitting your application. Most families are happy to help — they just want to 
            understand what they're agreeing to.
        </div>
        """, unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        with col1:
            if st.button("← Back", use_container_width=True, key="back4"):
                st.session_state.step = 3
                st.rerun()
        with col2:
            if st.button("Review Application →", use_container_width=True, key="next4"):
                st.session_state.step = 5
                st.session_state.g1_name = g1_name
                st.session_state.g2_name = g2_name
                st.rerun()
    
    # Step 5: Review
    elif st.session_state.step == 5:
        st.subheader("✅ Review Your Application")
        st.write("Please review your information before submitting.")
        
        loan_amt = st.session_state.get('loan_amount', '$30,000')
        loan_val = int(loan_amt.replace('$', '').replace(',', ''))
        
        credit = st.session_state.get('credit_score', 'Good (680-719)')
        rates = {"Excellent (720+)": 9.5, "Good (680-719)": 10.5, "Fair (640-679)": 11.5, "Below 640": 12.5}
        rate = rates.get(credit, 10.5)
        monthly = calculate_payment(loan_val, rate, 20)
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("#### 💰 Loan Details")
            st.markdown(f"""
            | | |
            |---|---|
            | **Loan Amount** | {loan_amt} |
            | **Term** | 20 years |
            | **Estimated Rate** | {rate}% APR |
            | **Monthly Payment** | ${monthly:,}/mo |
            | **Origination Fee** | $499 |
            """)
            
            st.markdown("#### 👥 Guarantors")
            st.markdown(f"""
            | | |
            |---|---|
            | **Guarantor 1** | {st.session_state.get('g1_name', 'Not provided')} |
            | **Guarantor 2** | {st.session_state.get('g2_name', 'Not provided')} |
            """)
        
        with col2:
            st.markdown("#### 💑 Applicants")
            st.markdown(f"""
            | | |
            |---|---|
            | **Partner 1** | {st.session_state.get('p1_name', 'Partner 1')} |
            | **Partner 2** | {st.session_state.get('p2_name', 'Partner 2')} |
            | **Combined Income** | ${st.session_state.get('combined_income', 100000):,}/year |
            | **Wedding Date** | {st.session_state.get('wedding_date', 'TBD')} |
            """)
        
        st.markdown("---")
        
        agree = st.checkbox("I authorize Perfect Day and its bank partner to verify my information and perform a soft credit inquiry. I understand this will NOT affect my credit score. A hard inquiry will only occur if I accept a loan offer.")
        
        agree2 = st.checkbox("I confirm that the information provided is accurate and complete to the best of my knowledge.")
        
        col1, col2 = st.columns(2)
        with col1:
            if st.button("← Back", use_container_width=True, key="back5"):
                st.session_state.step = 4
                st.rerun()
        with col2:
            if st.button("Submit Application", use_container_width=True, key="submit", disabled=not (agree and agree2)):
                st.session_state.step = 6
                import random
                st.session_state.app_number = f"PD-2026-{random.randint(1000, 9999)}"
                st.rerun()
    
    # Success
    elif st.session_state.step == 6:
        st.balloons()
        st.markdown("""
        <div style="text-align: center; padding: 40px;">
            <div style="font-size: 5rem;">🎉</div>
            <h2 style="color: #27ae60;">Application Submitted!</h2>
            <p style="font-size: 1.2rem; color: #666;">Thank you for choosing Perfect Day</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.success(f"**Your Application Number:** {st.session_state.get('app_number', 'PD-2026-1234')}")
        
        st.markdown("""
        ### What Happens Next?
        
        1. **📧 Guarantor Invitations (Today)**  
           We'll email your guarantors with instructions to complete their portion. This typically takes them about 10 minutes.
        
        2. **📋 Application Review (1-2 Days)**  
           Once your guarantors complete their sections, our team reviews your complete application.
        
        3. **📞 Decision & Next Steps (2-3 Days)**  
           You'll receive an email with your loan decision. If approved, we'll schedule a brief call to finalize details.
        
        4. **💰 Funding (Within 1 Week of Approval)**  
           Funds are deposited directly to your bank account.
        """)
        
        st.markdown("""
        <div class="info-box">
            <strong>Questions?</strong> Our team is here to help.<br>
            📞 Call us: <strong>(801) 555-0123</strong><br>
            ✉️ Email: <strong>hello@perfectday.com</strong>
        </div>
        """, unsafe_allow_html=True)
        
        if st.button("Return to Home", use_container_width=True):
            st.session_state.step = 1
            st.rerun()

# ============ HOW IT WORKS ============
elif page == "❓ How It Works":
    st.header("How Perfect Day Works")
    st.write("From application to funding in 5 simple steps")
    
    steps_data = [
        ("📱", "1. Apply Online", "Complete our simple application in about 15 minutes. We'll ask about your wedding, your finances, and your guarantors. No credit impact at this stage."),
        ("👨‍👩‍👧‍👦", "2. Guarantors Complete Their Portion", "Your two guarantors receive an email invitation to provide their information. This takes them about 10 minutes each."),
        ("📋", "3. We Review Everything", "Our team reviews your complete application package. We verify income, check credit, and assess the overall picture."),
        ("✅", "4. Get Your Decision", "Within 2-3 business days, you'll receive your loan decision by email. If approved, we'll share your exact rate and terms."),
        ("💒", "5. Get Funded & Plan Your Day", "Accept your offer, sign digitally, and funds are deposited to your account within a week. Start booking those vendors!")
    ]
    
    for icon, title, desc in steps_data:
        st.markdown(f"""
        <div class="step-card" style="display: flex; align-items: flex-start; gap: 20px; text-align: left; margin-bottom: 20px;">
            <div style="font-size: 2.5rem;">{icon}</div>
            <div>
                <h4 style="margin: 0 0 10px 0; color: #1e3a5f;">{title}</h4>
                <p style="margin: 0; color: #666;">{desc}</p>
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.subheader("Loan Terms at a Glance")
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
        | Term | Details |
        |---|---|
        | **Loan Amounts** | $10,000 - $50,000 |
        | **Interest Rate** | Prime + 2% (currently ~10.5%) |
        | **Loan Term** | 20 years |
        | **Origination Fee** | $499 |
        | **Prepayment Penalty** | None |
        """)
    
    with col2:
        st.markdown("""
        | Requirement | Details |
        |---|---|
        | **Credit Score** | 640+ (primary borrower) |
        | **Guarantors** | 2 required (680+ credit) |
        | **Employment** | Verifiable income |
        | **Wedding Date** | Within 18 months |
        | **Debt-to-Income** | Under 45% |
        """)
    
    if st.button("Start Your Application →", use_container_width=True):
        st.session_state.step = 1
        st.rerun()

# ============ ABOUT GUARANTORS ============
elif page == "👨‍👩‍👧‍👦 About Guarantors":
    st.header("Understanding Guarantors")
    st.write("How our family-backed model helps you get better rates")
    
    st.markdown("""
    <div class="guarantor-box">
        <h3>Why We Require Guarantors</h3>
        <p style="font-size: 1.1rem;">Young couples often have limited credit history, which means higher rates from traditional lenders. 
        By having family members co-sign, we can tap into their established credit history and offer you 
        rates that are <strong>5-10% lower</strong> than credit cards or typical personal loans.</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.subheader("What Guarantors Commit To")
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
        <div class="feature-card">
            <h4>✅ They ARE agreeing to:</h4>
            <ul>
                <li>Make payments if the primary borrowers cannot</li>
                <li>Provide their financial information for qualification</li>
                <li>Have their credit checked (hard inquiry)</li>
                <li>Be contacted if payments are missed</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="feature-card">
            <h4>❌ They are NOT agreeing to:</h4>
            <ul>
                <li>Make regular monthly payments (that's your job)</li>
                <li>Pay anything upfront</li>
                <li>Be the primary contact for the loan</li>
                <li>Any fees or costs to them</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    st.subheader("Guarantor Requirements")
    
    st.markdown("""
    | Requirement | Details |
    |---|---|
    | **Number Required** | 2 (ideally one from each partner's family) |
    | **Credit Score** | 680+ (at least one should be 720+) |
    | **Income** | Combined income of 4x annual loan payment |
    | **Employment** | 2+ years stable employment |
    | **Relationship** | Parent, stepparent, grandparent, or close family |
    """)
    
    st.subheader("Why Families Say Yes")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("""
        <div class="feature-card">
            <h4>💰 No Upfront Cost</h4>
            <p>Unlike gifting cash for a wedding, guarantors don't pay anything unless there's a problem.</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="feature-card">
            <h4>📋 Structured Support</h4>
            <p>It's a formal way to help — clearer than informal family loans that can get awkward.</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="feature-card">
            <h4>📈 Builds Credit</h4>
            <p>Helps the couple build credit history, setting them up for future success.</p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("""
    <div class="info-box">
        <strong>💡 Talking to Your Guarantors</strong><br><br>
        We recommend having an honest conversation with potential guarantors before applying. 
        Most parents <em>want</em> to help their children — they just need to understand what they're signing up for. 
        Share this page with them, or have them call us at <strong>(801) 555-0123</strong> with any questions.
    </div>
    """, unsafe_allow_html=True)
    
    st.subheader("Frequently Asked Questions")
    
    with st.expander("What happens if we miss a payment?"):
        st.write("First, we'll contact you to understand the situation and work out a solution. If we can't reach you or resolve it, we'll then reach out to your guarantors. Most issues are resolved without guarantor involvement.")
    
    with st.expander("Will this affect my guarantor's credit score?"):
        st.write("The initial credit check (hard inquiry) may temporarily affect their score by a few points. After that, the loan doesn't appear on their credit report unless they have to make payments on your behalf.")
    
    with st.expander("Can my guarantor be removed later?"):
        st.write("After 24 months of on-time payments, you may be eligible to refinance and remove guarantors if your credit profile has improved sufficiently.")
    
    with st.expander("What if one guarantor backs out?"):
        st.write("You'll need to find a replacement guarantor before we can finalize the loan. We can pause your application while you work this out.")

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #888; font-size: 0.85rem;">
    <p>© 2026 Perfect Day. All rights reserved.</p>
    <p>Perfect Day is a loan origination platform. All loans are subject to credit approval and issued by our bank partner.</p>
    <p>NMLS# Pending | <a href="#" style="color: #888;">Privacy Policy</a> | <a href="#" style="color: #888;">Terms of Service</a></p>
</div>
""", unsafe_allow_html=True)
