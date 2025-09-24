import streamlit as st
import math
import random
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from datetime import datetime
import textwrap

# Page configuration
st.set_page_config(
    page_title="Accelera Financial Portal",
    page_icon="💼",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Global font styling - Times New Roman for entire website
st.markdown("""
<style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Source+Sans+Pro:wght@400;600;700&family=Inter:wght@300;400;500;600;700&family=Roboto:wght@300;400;500;700&family=Lato:wght@300;400;700&display=swap');
    
    /* Apply professional typography system */
    html, body, [class*="css"] {
        font-family: 'Inter', 'Roboto', sans-serif !important;
    }
    
    /* Headers and titles */
    h1, h2, h3, h4, h5, h6, .css-10trblm, .css-1629p8f, .element-container h1,
    .element-container h2, .element-container h3, .element-container h4 {
        font-family: 'Source Sans Pro', 'Inter', sans-serif !important;
        font-weight: 700 !important;
    }
    
    /* Main content text */
    .main .block-container, .css-1d391kg, .css-18e3th9, .css-1dp5vir,
    .css-1cpxqw2, .stMarkdown, .stText {
        font-family: 'Inter', 'Roboto', sans-serif !important;
    }
    
    /* Sidebar text */
    .css-1lcbmhc, .css-1d391kg, .sidebar .sidebar-content,
    .css-17eq0hr, .css-hby737, .stSidebar {
        font-family: 'Inter', 'Roboto', sans-serif !important;
    }
    
    /* Input fields and form elements */
    .stSelectbox, .stTextInput, .stNumberInput, .stTextArea,
    input, select, textarea, .css-2trqyj, .css-1wa3eu0 {
        font-family: 'Inter', 'Roboto', sans-serif !important;
    }
    
    /* Buttons */
    .stButton > button, .css-1cpxqw2, .css-19rxjzo,
    button, .css-1x8cf1d, .css-qrbaxs {
        font-family: 'Inter', 'Roboto', sans-serif !important;
        font-weight: 500 !important;
    }
    
    /* Labels and captions */
    .css-1cpxqw2, .css-1d391kg, .css-18e3th9,
    label, .stCaption, .css-1aumxhk {
        font-family: 'Inter', 'Roboto', sans-serif !important;
    }
    
    /* Data frames and tables */
    .dataframe, table, th, td, .css-1offfwp {
        font-family: 'Inter', 'Roboto', monospace !important;
    }
    
    /* Metrics and indicators */
    .css-1xarl3l, .css-1wivap2, .stMetric {
        font-family: 'Inter', 'Roboto', sans-serif !important;
        font-weight: 600 !important;
    }
    
    /* All other text elements */
    .css-183lzff, .css-16huue1, .css-1vbkxwb, .css-1wivap2,
    p, span, div, .stWrite {
        font-family: 'Inter', 'Roboto', sans-serif !important;
    }
    
    /* Fix markdown text rendering and spacing */
    .stMarkdown {
        font-family: 'Inter', 'Roboto', sans-serif !important;
        font-style: normal !important;
        font-weight: normal !important;
        white-space: normal !important;
        word-spacing: 0.15em !important;
        letter-spacing: 0.02em !important;
    }
    
    /* Credit card names and accent elements */
    .accent-text, .card-name, .premium-feature {
        font-family: 'Lato', 'Inter', sans-serif !important;
        font-weight: 400 !important;
    }
    
    /* Ensure all text is rendered normally with consistent size */
    * {
        font-style: normal !important;
        font-size: 14px !important;
    }
    
    /* Standardize text sizes across all elements */
    .stMarkdown, .stMarkdown p, .stMarkdown div, .stMarkdown span,
    .stWrite, .css-1d391kg, .css-18e3th9, .css-1cpxqw2,
    p, span, div, label, .stCaption {
        font-size: 14px !important;
        line-height: 1.4 !important;
    }
    
    /* Maintain header hierarchy but consistent sizing within categories */
    h1, .css-10trblm { font-size: 28px !important; }
    h2, .css-1629p8f { font-size: 24px !important; }
    h3 { font-size: 20px !important; }
    h4, h5, h6 { font-size: 16px !important; }
    
    /* Form elements consistent sizing */
    .stSelectbox, .stTextInput, .stNumberInput, .stTextArea,
    input, select, textarea, .stButton > button {
        font-size: 14px !important;
    }
</style>
""", unsafe_allow_html=True)

# Corporate-Luxury Financial Color Palette - Professional & Sophisticated
COLORS = {
    # Primary Brand Colors
    "corporate_blue": "#1e40af",        # Primary brand color - headers, CTAs
    "charcoal_elite": "#1f2937",        # Premium dark accent - navigation
    "premium_gold": "#f59e0b",          # Luxury accent - highlights, badges
    
    # Product Category Colors
    "credit_cards": "#6366f1",          # Trustworthy purple for credit products
    "personal_loans": "#0f766e",        # Sophisticated teal for loan products
    "mortgages": "#1e40af",             # Corporate blue for mortgage products
    
    # Supporting Colors
    "trust_blue": "#3b82f6",            # Secondary actions, links
    "luxury_purple": "#8b5cf6",         # Premium features, VIP sections
    "fresh_cyan": "#0ea5e9",            # Information panels, notifications
    
    # Neutral Foundation
    "text_dark": "#111827",             # Primary text, headings
    "text_medium": "#6b7280",           # Secondary text, captions
    "bg_light": "#f3f4f6",              # Page backgrounds, sections
    "card_white": "#ffffff",            # Cards, modals, forms
    "border_light": "#d1d5db",          # Borders, dividers
    
    # System Status Colors (Reserved for status only)
    "success": "#10b981",               # Approved, success states
    "error": "#ef4444",                 # Declined, error states
    "warning": "#f59e0b",               # Pending, caution states
    "info": "#3b82f6",                  # Information, neutral alerts
    
    # Legacy mappings for compatibility
    "wealthy_green": "#10b981",         # Maps to success
    "gold_investment": "#f59e0b",       # Maps to premium_gold
    "corporate_navy": "#1e40af",        # Maps to corporate_blue
    "risk_red": "#ef4444",              # Maps to error
    "charcoal_trust": "#1f2937",        # Maps to charcoal_elite
    
    # Additional legacy mappings
    "green_success": "#10b981",         # Maps to success
    "coral_warning": "#f59e0b",         # Maps to warning
    "gold_pure": "#f59e0b",             # Maps to premium_gold
    "emerald_wealth": "#10b981",        # Maps to success
    "charcoal_executive": "#1f2937",    # Maps to charcoal_elite
    "navy_deep": "#1e40af",             # Maps to corporate_blue
    "orange_energy": "#f59e0b",         # Maps to premium_gold
    "silver_light": "#d1d5db",          # Maps to border_light
    
    # Standard mappings for compatibility
    "navy": "#1e40af",                  # Maps to corporate_blue
    "teal": "#0f766e",                  # Maps to personal_loans
    "blue_gray": "#6b7280",             # Maps to text_medium
    "green": "#10b981",                 # Maps to success
    "orange": "#f59e0b",                # Maps to premium_gold/warning
    "red": "#ef4444",                   # Maps to error
    "text": "#111827",                  # Maps to text_dark
    "bg": "#f3f4f6",                    # Maps to bg_light
    "light": "#d1d5db"                  # Maps to border_light
}

# ---------------- Requirements/Policies ----------------
# Borderline thresholds for near-miss applicants
BORDERLINE_THRESHOLDS = {
    "credit_card": {"score_buffer": 20, "income_buffer": 500, "dti_buffer": 0.05},
    "mortgage": {"score_buffer": 30, "income_buffer": 1000, "dti_buffer": 0.03},
    "loan": {"score_buffer": 25, "income_buffer": 750, "dti_buffer": 0.04}
}
# Credit Card Types with different eligibility requirements
CREDIT_CARD_TYPES = {
    "Basic": {
        "minScore": 580, 
        "minIncome": 1500.0, 
        "maxDTI": 0.45,
        "icon": "🟢",
        "description": "Perfect for building or rebuilding credit",
        "benefits": ["1% cashback", "No annual fee", "Credit building tools"]
    },
    "Classic": {
        "minScore": 640, 
        "minIncome": 2500.0, 
        "maxDTI": 0.40,
        "icon": "🔵", 
        "description": "Great for everyday spending and rewards",
        "benefits": ["2% cashback", "Fraud protection", "Travel insurance"]
    },
    "Prime": {
        "minScore": 720, 
        "minIncome": 4000.0, 
        "maxDTI": 0.35,
        "icon": "🟡",
        "description": "Premium card for excellent credit",
        "benefits": ["3% cashback", "Airport lounge access", "Concierge service"]
    },
    "Platinum": {
        "minScore": 750, 
        "minIncome": 6000.0, 
        "maxDTI": 0.30,
        "icon": "⭐",
        "description": "Elite card with exclusive benefits", 
        "benefits": ["4% cashback", "VIP rewards", "Personal advisor"]
    }
}

# Keep CC_REQUIREMENTS for compatibility (using Basic card requirements)
CC_REQUIREMENTS = CREDIT_CARD_TYPES["Basic"]
MTG_REQUIREMENTS = {"minScore": 680, "maxDTI": 0.43, "minDownPct": 0.03, "maxLTV": 0.97, "minEmploymentMonths": 24}
LOAN_REQUIREMENTS = {"minScore": 600, "maxDTI": 0.45, "minIncome": 2500.0, "maxIncomeRatio": 0.30, "minBankruptcyYears": 4}

def currency(n):
    """Format number as currency"""
    return "${:,.0f}".format(n)

def md_safe(text):
    """Make text safe for Streamlit markdown by escaping MathJax triggers"""
    return text.replace("$", "\\$").replace("%", "\\%")

def say(*parts):
    """Helper function to join text parts with proper spacing."""
    return " ".join(str(p).strip() for p in parts if p is not None and str(p) != "")

def pct(x):
    """Format decimal as percentage"""
    return "{:.0f}%".format(x*100)

def apply_plotly_theme(fig):
    """Apply consistent typography theme to all Plotly charts"""
    fig.update_layout(
        font=dict(family='Inter, Roboto, sans-serif', size=14, color='black'),
        title_font=dict(family='Source Sans Pro, Inter, sans-serif', size=18, color='black'),
        xaxis=dict(
            title_font=dict(family='Inter, Roboto, sans-serif', size=14, color='black'),
            tickfont=dict(family='Inter, Roboto, sans-serif', size=12, color='black')
        ),
        yaxis=dict(
            title_font=dict(family='Inter, Roboto, sans-serif', size=14, color='black'),
            tickfont=dict(family='Inter, Roboto, sans-serif', size=12, color='black')
        ),
        legend=dict(
            font=dict(family='Inter, Roboto, sans-serif', size=12, color='black')
        )
    )
    # Update annotations to use consistent fonts
    fig.for_each_annotation(lambda a: a.update(font=dict(family='Inter, Roboto, sans-serif', size=12, color='black')))
    # Base layout
    fig.update_layout(
        font=dict(family="Georgia", size=12),
        paper_bgcolor="#ffffff",
        plot_bgcolor="#ffffff",
        title=dict(font=dict(size=20, family="Georgia", color="#0f172a")),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        margin=dict(l=40, r=30, t=60, b=40),
    )
    # Gridlines
    fig.update_xaxes(showgrid=True, gridcolor="#e5e7eb", zeroline=False)
    fig.update_yaxes(showgrid=True, gridcolor="#e5e7eb", zeroline=False)

    # ✅ IMPORTANT: return the figure, do NOT call this function again
    return fig

# ---------------- Decision Engines ----------------
def determine_credit_card_tier(score, income, dti, delinquency60):
    """Determine the highest credit card tier someone qualifies for"""
    if delinquency60:
        return None  # No card with recent delinquency
    
    # Check from highest tier to lowest
    for card_type in ["Platinum", "Prime", "Classic", "Basic"]:
        card_requirements = CREDIT_CARD_TYPES[card_type]
        if (score >= card_requirements["minScore"] and 
            income >= card_requirements["minIncome"] and 
            math.isfinite(dti) and dti <= card_requirements["maxDTI"]):
            return card_type
    
    return None  # Doesn't qualify for any card

def decide_credit_card(email, score, income, debt, delinquency60):
    """Credit card approval decision engine with tier determination"""
    reasons, ok = [], True
    tld = email.split(".")[-1] if "." in email else ""
    dti = (debt / income) if income else float("inf")
    
    # Check email validity
    if len(tld) < 2:
        ok = False
        reasons.append("Invalid email TLD (≥ 2 characters)")
    
    # Determine which credit card tier they qualify for
    qualified_tier = determine_credit_card_tier(score, income, dti, delinquency60)
    
    if qualified_tier is None:
        ok = False
        if delinquency60:
            reasons.append("Recent 60+ day delinquency (last 12 months)")
        if score < CC_REQUIREMENTS["minScore"]:
            reasons.append(f"Credit Score {score} below minimum requirement of {CC_REQUIREMENTS['minScore']}")
        if income < CC_REQUIREMENTS["minIncome"]:
            reasons.append(f"Monthly income {currency(income)} below minimum requirement of {currency(CC_REQUIREMENTS['minIncome'])}")
        if not math.isfinite(dti) or dti > CC_REQUIREMENTS["maxDTI"]:
            reasons.append(f"DTI {pct(dti if math.isfinite(dti) else 0)} exceeds maximum requirement of {pct(CC_REQUIREMENTS['maxDTI'])}")
    
    return ok, reasons, {"score": score, "income": income, "debt": debt, "dti": dti, "qualified_tier": qualified_tier}

def decide_mortgage(score, income, debt, home_price, down_payment, employment_months):
    """Mortgage approval decision engine"""
    reasons, ok = [], True
    dti = (debt / income) if income else float("inf")
    down_pct = (down_payment / home_price) if home_price else 0.0
    ltv = ((home_price - down_payment) / home_price) if home_price else float("inf")
    
    if score < MTG_REQUIREMENTS["minScore"]:
        ok = False
        reasons.append(f"Credit Score {score} below minimum requirement of {MTG_REQUIREMENTS['minScore']}")
    if not math.isfinite(dti) or dti > MTG_REQUIREMENTS["maxDTI"]:
        ok = False
        reasons.append(f"DTI {pct(dti if math.isfinite(dti) else 0)} exceeds maximum requirement of {pct(MTG_REQUIREMENTS['maxDTI'])}")
    if down_pct < MTG_REQUIREMENTS["minDownPct"]:
        ok = False
        reasons.append(f"Down payment {pct(down_pct)} below minimum requirement of {pct(MTG_REQUIREMENTS['minDownPct'])}")
    if employment_months < MTG_REQUIREMENTS["minEmploymentMonths"]:
        ok = False
        reasons.append(f"Employment history {employment_months} months below minimum requirement of {MTG_REQUIREMENTS['minEmploymentMonths']} months")
    if not math.isfinite(ltv) or ltv > MTG_REQUIREMENTS["maxLTV"]:
        ok = False
        reasons.append(f"LTV {pct(ltv if math.isfinite(ltv) else 0)} exceeds maximum requirement of {pct(MTG_REQUIREMENTS['maxLTV'])}")
    
    return ok, reasons, {"score": score, "income": income, "debt": debt, "dti": dti, "down_pct": down_pct, "ltv": ltv, "employment_months": employment_months}

def decide_loan(score, income, debt, loan_amount, bankruptcy_years):
    """Personal loan approval decision engine"""
    reasons, ok = [], True
    dti = (debt / income) if income else float("inf")
    cap = income * 12 * LOAN_REQUIREMENTS["maxIncomeRatio"]
    
    if score < LOAN_REQUIREMENTS["minScore"]:
        ok = False
        reasons.append(f"Credit Score {score} below minimum requirement of {LOAN_REQUIREMENTS['minScore']}")
    if income < LOAN_REQUIREMENTS["minIncome"]:
        ok = False
        reasons.append(f"Monthly income {currency(income)} is below minimum requirement of {currency(LOAN_REQUIREMENTS['minIncome'])}")
    if not math.isfinite(dti) or dti > LOAN_REQUIREMENTS["maxDTI"]:
        ok = False
        reasons.append(f"DTI {pct(dti if math.isfinite(dti) else 0)} exceeds maximum requirement of {pct(LOAN_REQUIREMENTS['maxDTI'])}")
    if loan_amount > cap:
        ok = False
        loan_amt_text = currency(loan_amount)
        cap_text = currency(cap)
        reasons.append("Loan amount " + loan_amt_text + " exceeds the 30% annual income cap of " + cap_text)
    if bankruptcy_years < LOAN_REQUIREMENTS["minBankruptcyYears"]:
        ok = False
        reasons.append(f"Bankruptcy within {LOAN_REQUIREMENTS['minBankruptcyYears']} years")
    
    return ok, reasons, {"score": score, "income": income, "debt": debt, "dti": dti, "loan_amount": loan_amount, "cap": cap, "bankruptcy_years": bankruptcy_years}

# ---------------- Borderline Handling Functions ----------------
def check_borderline_status(service_type, metrics, requirements):
    """Check if applicant is a borderline case for conditional approval"""
    borderline_status = {"is_borderline": False, "conditions": []}
    service_key = service_type.lower().replace(" ", "_")
    thresholds = BORDERLINE_THRESHOLDS.get(service_key, {})
    
    if service_type == "Credit Card":
        score_diff = requirements["minScore"] - metrics["score"]
        income_diff = requirements["minIncome"] - metrics["income"]
        dti_excess = metrics["dti"] - requirements["maxDTI"]
        
        if (0 < score_diff <= thresholds.get("score_buffer", 0) or 
            0 < income_diff <= thresholds.get("income_buffer", 0) or
            0 < dti_excess <= thresholds.get("dti_buffer", 0)):
            borderline_status["is_borderline"] = True
            
            if 0 < score_diff <= thresholds.get("score_buffer", 0):
                borderline_status["conditions"].append(f"Improve credit score by {score_diff} points within 90 days")
            if 0 < income_diff <= thresholds.get("income_buffer", 0):
                borderline_status["conditions"].append(f"Increase verifiable income by {currency(income_diff)} within 60 days")
            if 0 < dti_excess <= thresholds.get("dti_buffer", 0):
                borderline_status["conditions"].append(f"Reduce DTI by {pct(dti_excess)} through debt paydown")
    
    return borderline_status

def generate_personalized_feedback(service_type, metrics, requirements, decision, name="Customer", delinquency_date=None):
    """Generate personalized feedback with specific examples and improvement plans"""
    current_date = datetime.now()
    feedback = {
        "status": "APPROVED" if decision else "CONDITIONAL" if check_borderline_status(service_type, metrics, requirements)["is_borderline"] else "DECLINED",
        "detailed_analysis": [],
        "improvement_plan": [],
        "timeline": "6 months",
        "priority_actions": []
    }
    
    # Detailed Analysis (5+ bullets)
    if service_type == "Credit Card":
        score_gap = max(0, requirements["minScore"] - metrics["score"])
        income_gap = max(0, requirements["minIncome"] - metrics["income"])
        dti_excess = max(0, metrics["dti"] - requirements["maxDTI"])
        
        # Create detailed analysis with clear, supportive language
        feedback["detailed_analysis"] = []
        
        # Credit Score Analysis - Personalized and Simple
        if metrics['score'] >= requirements['minScore']:
            if metrics['score'] >= 750:
                score_analysis = f"**Credit Score Analysis**\n\nGreat news! Your credit score of {metrics['score']} is fantastic. You're well above our minimum of {requirements['minScore']}, which means you get our best interest rates and special perks. You're clearly great at managing your credit!"
            else:
                score_analysis = f"**Credit Score Analysis**\n\nYour credit score of {metrics['score']} looks good and meets our requirement of {requirements['minScore']}. This shows you pay your bills on time and handle credit responsibly. You qualify for good rates!"
        else:
            gap = score_gap
            score_analysis = f"**Credit Score Analysis**\n\nYour credit score is {metrics['score']}, which is {gap} points below what we need ({requirements['minScore']}). But here's the good news - you can improve this pretty quickly! Try paying down your credit cards so you're using less than 10% of your limits, and keep paying everything on time. You should see your score go up in 1-2 months."
        
        # Income Assessment - Personalized and Simple
        if metrics['income'] >= requirements['minIncome']:
            if metrics['income'] >= requirements['minIncome'] * 1.5:
                income_analysis = (
                    f"**Income Analysis:** You make **{currency(metrics['income'])}** per month. "
                    f"Our minimum requirement is **{currency(requirements['minIncome'])}** per month. "
                    "Since your income is way above our minimum, you can easily afford the payments and this really helps your application!"
                )
            else:
                income_analysis = (
                    f"**Income Analysis:** Your monthly income is **{currency(metrics['income'])}**, "
                    f"and our requirement is **{currency(requirements['minIncome'])}**. "
                    "Your steady income meets the requirement perfectly, so you can handle the monthly payments without any problem."
                )
        else:
            gap = requirements['minIncome'] - metrics['income']
            income_analysis = (
                f"**Income Analysis:** Your current income is **{currency(metrics['income'])}** per month, "
                f"but we need **{currency(requirements['minIncome'])}** per month. "
                f"You're short by **{currency(gap)}**. Consider overtime, side jobs, or freelance work to help close the gap."
            )

        # Monthly Budget Analysis - Personalized and Simple
        if metrics['dti'] <= requirements['maxDTI']:
            if metrics['dti'] <= requirements['maxDTI'] * 0.7:
                dti_analysis = f"**Monthly Budget Analysis**\n\nYou spend {pct(metrics['dti'])} of your income on debt payments, which is well under our limit of {pct(requirements['maxDTI'])}. This shows you're really good at managing your money and have plenty of room for a new credit card!"
            else:
                dti_analysis = f"**Monthly Budget Analysis**\n\nYou spend {pct(metrics['dti'])} of your income on debt payments, which is within our acceptable range of {pct(requirements['maxDTI'])}. You're managing your monthly bills well and staying in control of your finances."
        else:
            excess = metrics['dti'] - requirements['maxDTI']
            dti_analysis = f"**Monthly Budget Analysis**\n\nRight now, {pct(metrics['dti'])} of your income goes to debt payments, but we need it to be under {pct(requirements['maxDTI'])}. You're about {pct(excess)} over the limit. Try paying off some smaller debts first - even paying off one small balance can help a lot!"
        
        # Overall Assessment - Personalized and Simple
        if decision:
            risk_analysis = (
                f"**Overall Assessment:** You're exactly the kind of customer we love to work with! "
                "Based on everything we've reviewed, you're a low-risk borrower. "
                "This means you get our best interest rates, higher spending limits, and the best rewards. "
                "You clearly know how to handle credit responsibly!"
            )
        else:
            if score_gap <= 30:
                risk_analysis = (
                    f"**Overall Assessment:** You're close! Your profile shows you're on the right track, "
                    "but we need to see a bit more improvement in your credit score. "
                    "The good news is you're not far off — with some small changes, you could qualify within 3–6 months."
                )
            else:
                risk_analysis = (
                    f"**Overall Assessment:** Don't worry — this isn't a permanent 'no'! "
                    "Many of our best customers started where you are now. "
                    "You just need some time to build up your credit history and pay down debts. "
                    "With the right plan, most people qualify within 6–12 months."
                )

        feedback["detailed_analysis"] = [
            md_safe(score_analysis),
            md_safe(income_analysis),
            md_safe(dti_analysis),
            md_safe(risk_analysis)
        ]

        # Enhanced Priority Actions for Credit Cards
        if not decision and score_gap > 0:
            months_needed = max(3, score_gap // 15)

            feedback["improvement_plan"] = [
                f"**Priority 1**: Increase credit score by {score_gap} points to reach the {requirements['minScore']} minimum.",
                "**Action Items**: Pay down credit card balances below 30% utilization, set up autopay for all accounts.",
                f"**Timeline**: {months_needed} months with consistent payments and low utilization.",
                "**Expected Impact**: Each month of perfect payments can add 10–15 points to your score.",
                "**Monitoring**: Check your credit score monthly and reapply once the target is reached."
            ]

            feedback["timeline"] = f"{months_needed} months"

            feedback["priority_actions"] = [
                "**First 2 Weeks**: Review credit reports at annualcreditreport.com and dispute any errors immediately.",
                "**Weeks 3–4**: Pay down cards to under 10% utilization (example: keep $100 balance on a $1,000 limit).",
                "**Month 1**: Set up automatic payments on all accounts to avoid missed due dates.",
                "**Month 2**: Follow up on credit report disputes; resolved errors can add 10–30 points.",
                "**Month 3**: Consider consolidating high-interest cards with a lower-rate personal loan.",
                "**Month 4**: Ask a trusted family member to add you as an authorized user on their oldest, low-balance credit card.",
                "**Ongoing**: Avoid applying for new credit until your score improves.",
                "**Every Month**: Track your score with a free tool (bank app, Credit Karma) and investigate any unexpected drops."
            ]

        # Approved or borderline - maintenance actions (don't overwrite decline plan)
        if (decision or check_borderline_status(service_type, metrics, requirements)["is_borderline"]) and not feedback.get("priority_actions"):
            feedback["priority_actions"] = [
                "**Immediate**: Continue current responsible credit management practices.",
                "**Monthly**: Keep credit utilization below 30% across all cards.",
                "**Always**: Pay all bills on time to maintain excellent payment history.",
                "**Quarterly**: Review credit reports for accuracy and monitor score trends.",
                "**Yearly**: Consider requesting credit limit increases to improve utilization ratios."
            ]

        # End Credit Card section

    elif service_type == "Mortgage":
        score_gap = max(0, requirements["minScore"] - metrics.get("score", 0))
        dti_excess = max(0, metrics.get("dti", 0) - requirements["maxDTI"])
        # Generate detailed analysis for mortgages with proper syntax
        mtg_score_status = "meets" if metrics.get('score', 0) >= requirements['minScore'] else "falls short of"
        mtg_score_advice = (
            "Your excellent score qualifies you for the best mortgage rates (currently around 6.5-7%)."
            if metrics.get('score', 0) >= requirements['minScore']
            else "To improve: pay down credit cards to under 10% utilization, make all payments on time for 6+ months, and consider rapid credit repair services. Each 20-point increase can save you 0.25% on your mortgage rate, saving thousands over the loan term."
        )

        # For mortgages, income is evaluated through DTI rather than minimum income threshold
        mtg_income_advice = (
            "Your income supports the mortgage payments well when combined with your current DTI ratio."
            if metrics.get('dti', 0) <= requirements['maxDTI']
            else "To strengthen your income position: document overtime pay, bonuses, commission, rental income, or side business revenue. For example, $500 per month in documented rental income adds $6,000 to your annual qualifying income."
        )

        mtg_dti_status = "is within" if metrics.get('dti', 0) <= requirements['maxDTI'] else "exceeds"
        mtg_dti_advice = (
            "Your low DTI provides excellent borrowing capacity."
            if metrics.get('dti', 0) <= requirements['maxDTI']
            else "To reduce DTI: pay off car loans early, consolidate credit card debt, or delay major purchases. For example, paying off a $400 per month car payment can qualify you for $80,000 more in mortgage debt."
        )

        mtg_down_advice = (
            "Your down payment meets the minimum requirement, avoiding PMI costs."
            if metrics.get('down_pct', 0) >= requirements.get('minDownPct', 0.03)
            else "Increase down payment to avoid PMI (typically $100-300 per month on a $300,000 home). Consider gifts from family members, 401(k) loans, or first-time buyer programs like VA loans (0 percent down) or USDA loans (0 percent down in rural areas)."
        )

        mtg_emp_status = (
            "meets our requirement for consistent income verification"
            if metrics.get('employment_months', 0) >= requirements.get('minEmploymentMonths', 24)
            else "falls short of our 2-year requirement"
        )
        mtg_emp_advice = (
            "Your stable employment history strengthens your application significantly."
            if metrics.get('employment_months', 0) >= requirements.get('minEmploymentMonths', 24)
            else "If recently changed jobs, stay in the same field/industry. Gap periods can be explained with documentation. Self-employed applicants need 2 years of tax returns showing consistent income."
        )

        mtg_readiness = "high" if decision else "moderate" if score_gap <= 50 else "low"
        mtg_readiness_advice = (
            "You're well-positioned for competitive rates and terms." if decision else
            "Focus on strengthening the weakest areas first. For example, if credit is the main issue, spend 3-6 months improving it before applying, as mortgage rates are heavily credit-dependent."
        )

        feedback["detailed_analysis"] = [
            f"**Credit Score Analysis**: Current score of {metrics.get('score', 0)} {mtg_score_status} our minimum requirement of {requirements['minScore']} by {score_gap} points. {mtg_score_advice}",
            f"**Income Assessment**: Monthly income of {currency(metrics.get('income', 0))} supports mortgage qualification through DTI analysis. {mtg_income_advice}",
            f"**Debt-to-Income Evaluation**: Current DTI of {pct(metrics.get('dti', 0))} {mtg_dti_status} our maximum allowable DTI of {pct(requirements['maxDTI'])}. {mtg_dti_advice}",
            f"**Down Payment Analysis**: {mtg_down_advice}",
            f"**Employment History**: Employment stability {mtg_emp_status}. {mtg_emp_advice}",
            f"**Mortgage Readiness**: Overall application shows {mtg_readiness} readiness for mortgage approval. {mtg_readiness_advice}"
        ]

        if not decision:
            feedback["priority_actions"] = [
                "**Immediate (Month 1)**: Schedule meeting with mortgage pre-approval specialist to understand specific requirements for your situation. For example, they can explain if you qualify for first-time buyer programs that reduce down payment requirements or offer better rates.",
                f"**Month 1-2**: Increase down payment savings to 20 percent to avoid PMI (target ${int(metrics.get('home_value', 300000) * 0.2):,} for a ${metrics.get('home_value', 300000):,} home). For example, automate $500 per month transfers to a high-yield savings account, or consider cashing out non-retirement investments.",
                "**Month 2-3**: Work with certified financial planner to optimize DTI ratio. For example, consolidate credit card debt at lower rates, pay off car loans early, or delay major purchases. For example, paying off a $400 per month car payment can qualify you for $80,000 more in mortgage debt.",
                "**Month 3-6**: Pay down high-interest debts to reduce monthly obligations. For example, focus on credit cards above 15 percent APR first - each $100 per month payment reduction can qualify you for $20,000 more in mortgage debt.",
                "**Month 4**: Gather 2 years of tax returns, bank statements, and employment verification. For example, organize W-2s, 1099s, pay stubs from last 30 days, and 2 months of bank statements. Self-employed applicants need business tax returns and profit/loss statements.",
                "**Month 5**: Shop for competitive mortgage rates from 3-5 different lenders including banks, credit unions, and online lenders. For example, a 0.25 percent rate difference on a $400,000 loan saves $200 per month or $72,000 over the loan term.",
                "**Month 6**: Consider FHA loan if credit score is between 580-620 (3.5 percent down) or VA loan if military-eligible (0 percent down). For example, FHA allows gift funds for down payments and has more flexible DTI requirements.",
                "**Ongoing**: Track progress monthly and adjust savings/payment strategies. For example, use apps like Mint or YNAB to monitor spending, and increase savings rate if home prices rise faster than expected."
            ]
        else:
            feedback["priority_actions"] = [
                "**Next 30 days**: Get pre-approved and obtain pre-approval letter.",
                "**Month 1**: Start house hunting within approved price range.",
                "**Ongoing**: Continue saving for closing costs (3-5% of home price).",
                "**Before closing**: Maintain stable employment and avoid new debt.",
                "**Rate lock**: Consider locking in current interest rates if favorable."
            ]

    elif service_type == "Personal Loan":
        score_gap = max(0, requirements["minScore"] - metrics.get("score", 0))
        income_gap = max(0, requirements["minIncome"] - metrics.get("income", 0))
        dti_excess = max(0, metrics.get("dti", 0) - requirements["maxDTI"])
        
        # Generate detailed analysis for personal loans with comprehensive examples
        pl_score_status = "meets" if metrics.get('score', 0) >= requirements['minScore'] else "falls short of"
        pl_score_advice = "Your solid credit score qualifies you for competitive personal loan rates." if metrics.get('score', 0) >= requirements['minScore'] else "To improve: focus on paying down credit cards to under 30% utilization, make all payments on time, and dispute any errors on credit reports. For example, reducing utilization from 80% to 10% can increase your score by 30-50 points within 60 days."
        
        pl_income_status = "exceeds" if metrics.get('income', 0) >= requirements['minIncome'] else "is below"
        pl_income_advice = "Your strong income supports the loan payments comfortably." if metrics.get('income', 0) >= requirements['minIncome'] else "To increase qualifying income: document overtime pay, freelance work, side business revenue, or rental income. For example, $400 per month from gig work adds $4,800 to your annual qualifying income."
        
        pl_dti_status = "is within" if metrics.get('dti', 0) <= requirements['maxDTI'] else "exceeds"
        pl_dti_advice = "Your manageable DTI demonstrates good financial control." if metrics.get('dti', 0) <= requirements['maxDTI'] else "To reduce DTI: pay off smaller debts first, consolidate credit cards at lower rates, or increase income. For example, paying off a $200 per month student loan can free up that monthly payment capacity for the new personal loan."
        
        pl_rate_range_low = 7 if decision else 15
        pl_rate_range_high = 12 if decision else 25
        pl_risk_level = "low" if decision else "elevated"
        
        feedback["detailed_analysis"] = [
            f"**Credit Score Analysis**: Current score of {metrics.get('score', 0)} {pl_score_status} our minimum requirement of {requirements['minScore']} by {score_gap} points. {pl_score_advice}",
            f"**Income Assessment**: Monthly income of {currency(metrics.get('income', 0))} {pl_income_status} our minimum threshold of {currency(requirements['minIncome'])}. {pl_income_advice}",
            f"**Debt-to-Income Evaluation**: Current DTI of {pct(metrics.get('dti', 0))} {pl_dti_status} our maximum allowable DTI of {pct(requirements['maxDTI'])}. {pl_dti_advice}",
            f"**Loan Purpose**: Personal loan for {metrics.get('purpose', 'general purposes')} aligns with our lending criteria. Common approved purposes include debt consolidation, home improvements, medical expenses, or major purchases.",
            f"**Risk Assessment**: Application shows {pl_risk_level} risk profile for personal lending. {'Lower-risk borrowers qualify for better rates and higher loan amounts.' if decision else 'Higher-risk profiles can improve through 6 months of on-time payments and debt reduction.'}",
            f"**Interest Rate Estimate**: Qualified rate range would be {pl_rate_range_low}-{pl_rate_range_high} percent APR based on profile. For example, on a $15,000 loan, this means monthly payments of ${int((15000 * ((pl_rate_range_low/100/12) * (1 + pl_rate_range_low/100/12)**36)) / ((1 + pl_rate_range_low/100/12)**36 - 1))}-${int((15000 * ((pl_rate_range_high/100/12) * (1 + pl_rate_range_high/100/12)**36)) / ((1 + pl_rate_range_high/100/12)**36 - 1))} over 3 years."
        ]
        
        if not decision:
            feedback["priority_actions"] = [
                "**Week 1-2**: Focus on improving credit score through utilization reduction. For example, pay down your highest utilized credit card first. If you have a $1,000 limit card with a $900 balance, pay it down to under $300 (that's 30 percent utilization) immediately for a quick score boost.",
                "**Month 1**: Document all sources of income including side jobs, freelance work, rental income, or regular bonuses. For example, gather 1099s from freelance work, bank statements showing rental deposits, or letters from employers confirming regular overtime pay.",
                "**Month 1-3**: Pay down existing debts to improve debt-to-income ratio. For example, focus on high-payment debts like car loans or student loans - each $100 per month payment reduction improves your qualifying capacity significantly.",
                "**Month 2**: Consider secured credit card or credit builder loan to boost score. For example, a $500 secured card used for small purchases and paid in full monthly can add 20-40 points to your score within 3-6 months.",
                "**Month 3**: Apply for pre-qualified personal loan offers to gauge rates without hard inquiries. For example, check pre-qualified offers from your bank, credit union, or online platforms like LendingClub or SoFi.",
                "**Alternative**: Explore peer-to-peer lending platforms for better rates. For example, platforms like Prosper or Upstart may offer rates 2-5% lower than traditional banks, especially if you have strong income but limited credit history.",
                "**Option**: Consider co-signer with excellent credit (750+ score) to improve terms. For example, a co-signer can reduce your rate from 18% to 8%, saving thousands in interest over the loan term.",
                "**Month 4-6**: Reapply once credit improvements show on reports. For example, wait for new credit utilization to report (usually takes 30-45 days) and for any disputed items to be removed before submitting new applications."
            ]
        else:
            feedback["priority_actions"] = [
                "**Immediate**: Review and compare loan terms from multiple lenders.",
                "**This week**: Submit formal application with required documentation.",
                "**Before signing**: Negotiate interest rate based on competing offers.",
                "**After approval**: Set up automatic payments for potential rate discounts.",
                "**Ongoing**: Use loan funds responsibly for intended purpose only."
            ]
    
    return feedback

# ---------------- Individual Chart Functions ----------------
def create_individual_credit_score_chart(current_score, required_score, service_name):
    """Create individual bar chart for credit score comparison"""
    fig = go.Figure()
    
    # Current score bar
    fig.add_trace(go.Bar(
        name='Current Score',
        x=['Credit Score'],
        y=[current_score],
        marker_color=COLORS["navy"],
        text=[f"{current_score}"],
        textposition='inside',
        textfont=dict(color='white', size=14),
        hovertemplate='<b>Your Credit Score</b><br>Score: %{y}<br><extra></extra>'
    ))
    
    # Required score bar  
    fig.add_trace(go.Bar(
        name='Required Score',
        x=['Credit Score'],
        y=[required_score],
        marker_color=COLORS["orange"],
        text=[f"{required_score}"],
        textposition='inside',
        textfont=dict(color='white', size=14),
        hovertemplate='<b>Required Score</b><br>Minimum: %{y}<br><extra></extra>'
    ))
    
    # Add gap indicator if needed
    if current_score < required_score:
        gap = required_score - current_score
        fig.add_annotation(
            x=0,
            y=max(current_score, required_score) + 50,
            text=f"Gap: {gap} points",
            showarrow=True,
            arrowhead=2,
            arrowcolor=COLORS["red"],
            font=dict(color=COLORS["red"], size=12)
        )
    
    fig.update_layout(
        title=f"Credit Score Analysis - {service_name}",
        xaxis_title="Metric",
        yaxis_title="Credit Score",
        barmode='group',
        template='plotly_white',
        height=400,
        showlegend=True
    )
    
    return apply_plotly_theme(fig)

def create_individual_income_chart(current_income, required_income, service_name):
    """Create individual bar chart for income comparison"""
    fig = go.Figure()
    
    fig.add_trace(go.Bar(
        name='Current Income',
        x=['Monthly Income'],
        y=[current_income],
        marker_color=COLORS["green"],
        text=[f"{currency(current_income)}"],
        textposition='inside',
        textfont=dict(color='white', size=12),
        hovertemplate='<b>Your Income</b><br>Amount: %{y}<br><extra></extra>'
    ))
    
    fig.add_trace(go.Bar(
        name='Required Income',
        x=['Monthly Income'],
        y=[required_income],
        marker_color=COLORS["blue_gray"],
        text=[f"{currency(required_income)}"],
        textposition='inside',
        textfont=dict(color='white', size=12),
        hovertemplate='<b>Required Income</b><br>Minimum: %{y}<br><extra></extra>'
    ))
    
    fig.update_layout(
        title=f"Income Analysis - {service_name}",
        xaxis_title="Metric",
        yaxis_title="Monthly Income (USD)",
        barmode='group',
        template='plotly_white',
        height=400,
        showlegend=True
    )
    
    return apply_plotly_theme(fig)

def create_dti_pie_chart(current_income, current_debt, max_allowed_dti, service_name):
    """Create pie chart showing DTI breakdown"""
    if current_income <= 0:
        # Handle edge case where income is zero or negative
        fig = go.Figure(data=[go.Pie(
            labels=['No Income Data'],
            values=[1],
            hole=0.4,
            marker_colors=[COLORS["light"]],
            textinfo='label',
            hovertemplate='<b>No Income Data</b><br>Cannot calculate DTI<br><extra></extra>'
        )])
        fig.update_layout(
            title=f"Debt-to-Income Breakdown - {service_name}<br><sub>Income Required for Analysis</sub>",
            title_font=dict(color='black', family='Source Sans Pro, Inter, sans-serif', size=16),
            template='plotly_white',
            height=400,
            showlegend=False,
            font=dict(color='black', family='Inter, Roboto, sans-serif'),
            annotations=[dict(text="N/A", x=0.5, y=0.5, font_size=16, font_color='black', showarrow=False)]
        )
        return apply_plotly_theme(fig)
    
    current_dti = current_debt / current_income
    max_debt_allowed = max_allowed_dti * current_income
    available_capacity = max(0, max_debt_allowed - current_debt)
    remaining_income = max(0, current_income - current_debt)
    
    # Ensure no negative values
    if remaining_income < available_capacity:
        available_capacity = remaining_income
        remaining_income = 0
    else:
        remaining_income = remaining_income - available_capacity
    
    labels = ['Current Debt Payments', 'Available Debt Capacity', 'Free Income']
    values = [current_debt, available_capacity, remaining_income]
    colors = [COLORS["error"], COLORS["warning"], COLORS["success"]]
    
    fig = go.Figure(data=[go.Pie(
        labels=labels,
        values=values,
        hole=0.4,
        marker_colors=colors,
        textinfo='label+percent+value',
        texttemplate='<b>%{label}</b><br>%{percent}<br>%{value}',
        hovertemplate='<b>%{label}</b><br>Amount: $%{value:,.0f}<br>Percentage: %{percent}<br><extra></extra>'
    )])
    
    fig.update_layout(
        title=f"Debt-to-Income Breakdown - {service_name}<br><sub>Current DTI: {pct(current_dti)} | Max Allowed: {pct(max_allowed_dti)}</sub>",
        title_font=dict(color='black', family='Source Sans Pro, Inter, sans-serif', size=16),
        template='plotly_white',
        height=400,
        showlegend=True,
        font=dict(color='black', family='Inter, Roboto, sans-serif'),
        annotations=[dict(text=f"DTI<br>{pct(current_dti)}", x=0.5, y=0.5, font_size=16, font_color='black', showarrow=False)]
    )
    
    return apply_plotly_theme(fig)

def create_progress_gauge_chart(current_value, target_value, metric_name, is_percentage=False):
    """Create gauge chart for progress tracking"""
    progress_pct = min(100, (current_value / target_value) * 100) if target_value > 0 else 0
    
    fig = go.Figure(go.Indicator(
        mode = "gauge+number+delta",
        value = current_value,
        domain = {'x': [0, 1], 'y': [0, 1]},
        title = {'text': metric_name},
        delta = {'reference': target_value},
        gauge = {
            'axis': {'range': [None, target_value * 1.2]},
            'bar': {'color': COLORS["navy"]},
            'steps': [
                {'range': [0, target_value * 0.7], 'color': COLORS["light"]},
                {'range': [target_value * 0.7, target_value], 'color': COLORS["orange"]}
            ],
            'threshold': {
                'line': {'color': COLORS["red"], 'width': 4},
                'thickness': 0.75,
                'value': target_value
            }
        }
    ))
    
    fig.update_layout(
        template='plotly_white',
        height=400,
        font={'size': 12, 'color': 'black'}
    )
    
    return apply_plotly_theme(fig)

# ---------------- Advanced Chart Functions ----------------
def create_histogram_chart(data, title, x_label, bin_size=20):
    """Create histogram for data distribution analysis"""
    fig = go.Figure(data=[go.Histogram(
        x=data,
        nbinsx=bin_size,
        marker_color=COLORS["teal"],
        marker_line_color=COLORS["navy"],
        marker_line_width=1.5,
        opacity=0.7,
        hovertemplate='<b>Range:</b> %{x}<br><b>Count:</b> %{y}<br><extra></extra>'
    )])
    
    fig.update_layout(
        title=title,
        title_font=dict(color='black', family='Source Sans Pro, Inter, sans-serif', size=16),
        xaxis_title=x_label,
        yaxis_title="Frequency",
        xaxis=dict(title_font=dict(color='black', family='Inter, Roboto, sans-serif'), tickfont=dict(color='black', family='Inter, Roboto, sans-serif')),
        yaxis=dict(title_font=dict(color='black', family='Inter, Roboto, sans-serif'), tickfont=dict(color='black', family='Inter, Roboto, sans-serif')),
        template='plotly_white',
        height=400,
        bargap=0.1,
        font=dict(color='black', family='Inter, Roboto, sans-serif')
    )
    return apply_plotly_theme(fig)

def create_multi_line_chart(x_data, y_datasets, title, x_label, y_label, line_names):
    """Create grouped vertical bar chart for comparing trends"""
    fig = go.Figure()
    
    colors = [COLORS["navy"], COLORS["teal"], COLORS["green"], COLORS["orange"], COLORS["red"]]
    
    for i, (y_data, name) in enumerate(zip(y_datasets, line_names)):
        fig.add_trace(go.Bar(
            x=x_data,
            y=y_data,
            name=name,
            marker_color=colors[i % len(colors)],
            hovertemplate=f'<b>{name}</b><br>%{{x}}: %{{y}}<br><extra></extra>'
        ))
    
    fig.update_layout(
        title=title,
        title_font=dict(color='black', family='Source Sans Pro, Inter, sans-serif', size=16),
        xaxis_title=x_label,
        yaxis_title=y_label,
        xaxis=dict(title_font=dict(color='black', family='Inter, Roboto, sans-serif'), tickfont=dict(color='black', family='Inter, Roboto, sans-serif')),
        yaxis=dict(title_font=dict(color='black', family='Inter, Roboto, sans-serif'), tickfont=dict(color='black', family='Inter, Roboto, sans-serif')),
        template='plotly_white',
        height=450,
        barmode='group',
        font=dict(color='black', family='Inter, Roboto, sans-serif')
    )
    return apply_plotly_theme(fig)

def create_area_chart(x_data, y_datasets, title, x_label, y_label, area_names):
    """Create stacked vertical bar chart for cumulative data"""
    fig = go.Figure()
    
    colors = [COLORS["navy"], COLORS["teal"], COLORS["green"], COLORS["orange"], COLORS["blue_gray"]]
    
    for i, (y_data, name) in enumerate(zip(y_datasets, area_names)):
        fig.add_trace(go.Bar(
            x=x_data,
            y=y_data,
            name=name,
            marker_color=colors[i % len(colors)],
            hovertemplate=f'<b>{name}</b><br>%{{x}}: %{{y}}<br><extra></extra>'
        ))
    
    fig.update_layout(
        title=title,
        title_font=dict(color='black', family='Source Sans Pro, Inter, sans-serif', size=16),
        xaxis_title=x_label,
        yaxis_title=y_label,
        xaxis=dict(title_font=dict(color='black', family='Inter, Roboto, sans-serif'), tickfont=dict(color='black', family='Inter, Roboto, sans-serif')),
        yaxis=dict(title_font=dict(color='black', family='Inter, Roboto, sans-serif'), tickfont=dict(color='black', family='Inter, Roboto, sans-serif')),
        template='plotly_white',
        height=450,
        barmode='stack',
        font=dict(color='black', family='Inter, Roboto, sans-serif')
    )
    return apply_plotly_theme(fig)

def create_box_plot(data_dict, title, y_label):
    """Create vertical bar chart for statistical distribution analysis"""
    fig = go.Figure()
    
    categories = list(data_dict.keys())
    means = [np.mean(values) for values in data_dict.values()]
    colors = [COLORS["navy"], COLORS["teal"], COLORS["green"], COLORS["orange"]]
    
    fig.add_trace(go.Bar(
        x=categories,
        y=means,
        marker_color=colors[:len(categories)],
        hovertemplate='<b>%{x}</b><br>Average ' + y_label + ': %{y:.2f}<br><extra></extra>'
    ))
    
    fig.update_layout(
        title=title,
        title_font=dict(color='black', family='Source Sans Pro, Inter, sans-serif', size=16),
        xaxis_title="Service Type",
        yaxis_title=f"Average {y_label}",
        xaxis=dict(title_font=dict(color='black', family='Inter, Roboto, sans-serif'), tickfont=dict(color='black', family='Inter, Roboto, sans-serif')),
        yaxis=dict(title_font=dict(color='black', family='Inter, Roboto, sans-serif'), tickfont=dict(color='black', family='Inter, Roboto, sans-serif')),
        template='plotly_white',
        height=450,
        showlegend=False,
        font=dict(color='black', family='Inter, Roboto, sans-serif')
    )
    return apply_plotly_theme(fig)

def create_waterfall_chart(categories, values, title):
    """Create vertical bar chart for step-by-step analysis"""
    fig = go.Figure()
    
    # Convert waterfall data to positive values for bar chart
    bar_values = [abs(v) if v != 0 else 10 for v in values[1:-1]]  # Skip starting/ending scores
    bar_categories = categories[1:-1]  # Skip starting/ending categories
    colors = [COLORS["green"] if v > 0 else COLORS["red"] for v in values[1:-1]]
    
    fig.add_trace(go.Bar(
        x=bar_categories,
        y=bar_values,
        marker_color=colors,
        text=[f"+{v}" if values[i+1] > 0 else f"{values[i+1]}" for i, v in enumerate(bar_values)],
        textposition='outside',
        hovertemplate='<b>%{x}</b><br>Impact: %{text} points<br><extra></extra>'
    ))
    
    fig.update_layout(
        title=title,
        title_font=dict(color='black', family='Source Sans Pro, Inter, sans-serif', size=16),
        xaxis_title="Improvement Factors",
        yaxis_title="Score Impact (Points)",
        xaxis=dict(title_font=dict(color='black', family='Inter, Roboto, sans-serif'), tickfont=dict(color='black', family='Inter, Roboto, sans-serif')),
        yaxis=dict(title_font=dict(color='black', family='Inter, Roboto, sans-serif'), tickfont=dict(color='black', family='Inter, Roboto, sans-serif')),
        template='plotly_white',
        height=450,
        showlegend=False,
        font=dict(color='black', family='Inter, Roboto, sans-serif')
    )
    return apply_plotly_theme(fig)

def create_heatmap_chart(data_matrix, x_labels, y_labels, title):
    """Create vertical bar chart for correlation analysis"""
    fig = go.Figure()
    
    # Extract diagonal correlations (self-correlations are 1.0, so use off-diagonal)
    correlations = []
    labels = []
    for i in range(len(data_matrix)):
        for j in range(i + 1, len(data_matrix[i])):
            correlations.append(abs(data_matrix[i][j]))  # Use absolute correlation
            labels.append(f"{x_labels[i]} vs {y_labels[j]}")
    
    colors = [COLORS["navy"], COLORS["teal"], COLORS["green"]]
    
    fig.add_trace(go.Bar(
        x=labels,
        y=correlations,
        marker_color=colors[:len(correlations)],
        hovertemplate='<b>%{x}</b><br>Correlation: %{y:.2f}<br><extra></extra>'
    ))
    
    fig.update_layout(
        title=title,
        title_font=dict(color='black', family='Source Sans Pro, Inter, sans-serif', size=16),
        xaxis_title="Metric Pairs",
        yaxis_title="Correlation Strength",
        xaxis=dict(title_font=dict(color='black', family='Inter, Roboto, sans-serif'), tickfont=dict(color='black', family='Inter, Roboto, sans-serif')),
        yaxis=dict(title_font=dict(color='black', family='Inter, Roboto, sans-serif'), tickfont=dict(color='black', family='Inter, Roboto, sans-serif')),
        template='plotly_white',
        height=450,
        showlegend=False,
        font=dict(color='black', family='Inter, Roboto, sans-serif')
    )
    return apply_plotly_theme(fig)

def create_funnel_chart(stages, values, title):
    """Create vertical bar chart for application flow"""
    fig = go.Figure()
    
    colors = [COLORS["navy"], COLORS["teal"], COLORS["green"], COLORS["orange"]]
    
    fig.add_trace(go.Bar(
        x=stages,
        y=values,
        marker_color=colors[:len(stages)],
        text=values,
        textposition='outside',
        hovertemplate='<b>%{x}</b><br>Count: %{y}<br><extra></extra>'
    ))
    
    fig.update_layout(
        title=title,
        title_font=dict(color='black', family='Source Sans Pro, Inter, sans-serif', size=16),
        xaxis_title="Application Stage",
        yaxis_title="Number of Applications",
        xaxis=dict(title_font=dict(color='black', family='Inter, Roboto, sans-serif'), tickfont=dict(color='black', family='Inter, Roboto, sans-serif')),
        yaxis=dict(title_font=dict(color='black', family='Inter, Roboto, sans-serif'), tickfont=dict(color='black', family='Inter, Roboto, sans-serif')),
        template='plotly_white',
        height=450,
        showlegend=False,
        font=dict(color='black', family='Inter, Roboto, sans-serif')
    )
    return apply_plotly_theme(fig)

def create_violin_plot(data_dict, title, y_label):
    """Create vertical bar chart for advanced distribution analysis"""
    fig = go.Figure()
    
    categories = list(data_dict.keys())
    medians = [np.median(values) for values in data_dict.values()]
    colors = [COLORS["navy"], COLORS["teal"], COLORS["green"], COLORS["orange"]]
    
    fig.add_trace(go.Bar(
        x=categories,
        y=medians,
        marker_color=colors[:len(categories)],
        hovertemplate='<b>%{x}</b><br>Median ' + y_label + ': %{y:.2f}<br><extra></extra>'
    ))
    
    fig.update_layout(
        title=title,
        title_font=dict(color='black', family='Source Sans Pro, Inter, sans-serif', size=16),
        xaxis_title="Service Type",
        yaxis_title=f"Median {y_label}",
        xaxis=dict(title_font=dict(color='black', family='Inter, Roboto, sans-serif'), tickfont=dict(color='black', family='Inter, Roboto, sans-serif')),
        yaxis=dict(title_font=dict(color='black', family='Inter, Roboto, sans-serif'), tickfont=dict(color='black', family='Inter, Roboto, sans-serif')),
        template='plotly_white',
        height=450,
        showlegend=False,
        font=dict(color='black', family='Inter, Roboto, sans-serif')
    )
    return apply_plotly_theme(fig)

def create_advanced_progress_chart(dates, scores, target, additional_metrics=None, name="Customer"):
    """Create advanced multi-metric progress chart"""
    fig = make_subplots(
        rows=2, cols=1,
        subplot_titles=('Credit Score Progress', 'Additional Metrics'),
        vertical_spacing=0.1,
        row_heights=[0.7, 0.3]
    )
    
    # Main credit score line with area fill
    fig.add_trace(go.Scatter(
        x=dates, y=scores,
        mode='lines+markers',
        name='Credit Score',
        line=dict(color=COLORS["navy"], width=4),
        fill='tonexty',
        fillcolor=f'rgba(13, 37, 63, 0.2)',
        hovertemplate='<b>%{x}</b><br>Credit Score: %{y}<br><extra></extra>'
    ), row=1, col=1)
    
    # Target line
    fig.add_hline(y=target, line_dash="dash", line_color=COLORS["orange"],
                  annotation_text=f"Target: {target}")
    
    # Additional metrics if provided
    if additional_metrics:
        colors_extra = [COLORS["teal"], COLORS["green"], COLORS["blue_gray"]]
        for i, (metric_name, metric_data) in enumerate(additional_metrics.items()):
            fig.add_trace(go.Scatter(
                x=dates, y=metric_data,
                mode='lines+markers',
                name=metric_name,
                line=dict(color=colors_extra[i % len(colors_extra)], width=2),
                hovertemplate=f'<b>%{{x}}</b><br>{metric_name}: %{{y}}<br><extra></extra>'
            ), row=2, col=1)
    
    fig.update_layout(
        title=f"{name}'s Comprehensive Financial Progress",
        title_font=dict(color='black', family='Source Sans Pro, Inter, sans-serif', size=16),
        template='plotly_white',
        height=600,
        hovermode='x unified',
        font=dict(color='black', family='Inter, Roboto, sans-serif')
    )
    
    return apply_plotly_theme(fig)

# ---------------- Enhanced Plotting Functions ----------------
def create_comparison_chart(labels, you_vals, req_vals, title, y_axis_title, is_percentage=False, req_type="max"):
    """Create enhanced comparison chart with hover tooltips"""
    fig = go.Figure()
    
    # Application data
    fig.add_trace(go.Bar(
        name='Application Data',
        x=labels,
        y=you_vals,
        marker_color=COLORS["navy"],
        hovertemplate='<b>%{x}</b><br>Submitted: %{y}<br><extra></extra>',
        text=[f"{v:.1f}{'%' if is_percentage else ''}" for v in you_vals],
        textposition='auto'
    ))
    
    # Requirements
    req_label = "Maximum Requirements" if req_type == "max" else "Minimum Requirements"
    fig.add_trace(go.Bar(
        name=req_label,
        x=labels,
        y=req_vals,
        marker_color=COLORS["orange"],
        hovertemplate=f'<b>%{{x}}</b><br>{req_label}: %{{y}}<br><extra></extra>',
        text=[f"{v:.1f}{'%' if is_percentage else ''}" for v in req_vals],
        textposition='auto'
    ))
    
    fig.update_layout(
        title=title,
        title_font=dict(color='black', family='Source Sans Pro, Inter, sans-serif', size=16),
        xaxis_title="Requirements Category",
        yaxis_title=y_axis_title,
        xaxis=dict(title_font=dict(color='black', family='Inter, Roboto, sans-serif'), tickfont=dict(color='black', family='Inter, Roboto, sans-serif')),
        yaxis=dict(title_font=dict(color='black', family='Inter, Roboto, sans-serif'), tickfont=dict(color='black', family='Inter, Roboto, sans-serif')),
        barmode='group',
        template='plotly_white',
        height=500,
        showlegend=True,
        hovermode='x unified',
        font=dict(color='black', family='Inter, Roboto, sans-serif')
    )
    
    return apply_plotly_theme(fig)

def create_scatter_plot(df, title):
    """Create vertical bar chart for credit analysis"""
    fig = go.Figure()
    
    # Group by credit score ranges for bar chart
    score_ranges = ['300-549', '550-649', '650-749', '750-850']
    approved_counts = []
    declined_counts = []
    
    ranges = [(300, 549), (550, 649), (650, 749), (750, 850)]
    
    for min_score, max_score in ranges:
        range_data = df[(df['credit_score'] >= min_score) & (df['credit_score'] <= max_score)]
        approved_counts.append(len(range_data[range_data['decision'] == 'Approved']))
        declined_counts.append(len(range_data[range_data['decision'] == 'Declined']))
    
    fig.add_trace(go.Bar(
        x=score_ranges,
        y=approved_counts,
        name='Approved',
        marker_color=COLORS["green_success"],
        hovertemplate='<b>%{x}</b><br>Approved: %{y}<br><extra></extra>'
    ))
    
    fig.add_trace(go.Bar(
        x=score_ranges,
        y=declined_counts,
        name='Declined',
        marker_color=COLORS["coral_warning"],
        hovertemplate='<b>%{x}</b><br>Declined: %{y}<br><extra></extra>'
    ))
    
    fig.update_layout(
        title=title,
        title_font=dict(color='black', family='Source Sans Pro, Inter, sans-serif', size=16),
        xaxis_title='Credit Score Range',
        yaxis_title='Number of Applications',
        xaxis=dict(title_font=dict(color='black', family='Inter, Roboto, sans-serif'), tickfont=dict(color='black', family='Inter, Roboto, sans-serif')),
        yaxis=dict(title_font=dict(color='black', family='Inter, Roboto, sans-serif'), tickfont=dict(color='black', family='Inter, Roboto, sans-serif')),
        template='plotly_white',
        height=450,
        barmode='group',
        font=dict(color='black', family='Inter, Roboto, sans-serif')
    )
    return apply_plotly_theme(fig)


def create_improvement_timeline_chart(timeline_months, current_score, target_score, improvement_areas):
    """Create improvement timeline chart showing progress milestones"""
    fig = go.Figure()
    
    # Always show upward progress - never downward
    if current_score >= target_score:
        # Show path to excellent credit (800+ is excellent)
        excellent_score = max(800, current_score + 50)  # Always go higher
        score_gap = excellent_score - current_score
        target_score = excellent_score  # Update target to excellent score
        title_text = "📈 Your Credit Score Optimization Timeline"
    else:
        # Standard improvement timeline (always upward)
        score_gap = target_score - current_score
        title_text = "📈 Your Credit Score Improvement Timeline"
    
    monthly_improvement = score_gap / timeline_months if timeline_months > 0 else 0
    
    months = list(range(0, timeline_months + 1))
    projected_scores = [current_score + (monthly_improvement * month) for month in months]
    month_labels = [f"Month {month}" if month > 0 else "Current" for month in months]
    
    # Main progress line
    fig.add_trace(go.Scatter(
        x=month_labels,
        y=projected_scores,
        mode='lines+markers',
        name='Credit Score Progress',
        line=dict(color=COLORS["wealthy_green"], width=4),
        marker=dict(color=COLORS["wealthy_green"], size=8),
        fill='tonexty',
        fillcolor='rgba(76, 175, 80, 0.1)',
        hovertemplate='<b>%{x}</b><br>Projected Score: %{y:.0f}<br><extra></extra>'
    ))
    
    # Target line
    fig.add_hline(
        y=target_score, 
        line_dash="dash", 
        line_color=COLORS["gold_investment"],
        annotation_text=f"Target: {target_score}", 
        annotation_position="bottom right"
    )
    
    # Add milestone markers
    if timeline_months >= 3:
        milestone_months = [timeline_months // 3, (2 * timeline_months) // 3, timeline_months]
        milestone_labels = ["Early Progress", "Mid-Point Check", "Goal Achievement"]
        milestone_symbols = ["circle", "diamond", "star"]  # Different symbol for each milestone
        
        for i, month_idx in enumerate(milestone_months):
            if month_idx < len(projected_scores):
                fig.add_trace(go.Scatter(
                    x=[month_labels[month_idx]],
                    y=[projected_scores[month_idx]],
                    mode='markers',
                    name=milestone_labels[i],
                    marker=dict(
                        color=COLORS["gold_investment"], 
                        size=12, 
                        symbol=milestone_symbols[i]  # Use different symbol for each milestone
                    ),
                    hovertemplate=f'<b>{milestone_labels[i]}</b><br>Score: %{{y:.0f}}<br><extra></extra>'
                ))
    
    fig.update_layout(
        title=title_text,
        title_font=dict(color='black', family='Source Sans Pro, Inter, sans-serif', size=16),
        xaxis_title="Timeline",
        yaxis_title="Credit Score",
        xaxis=dict(title_font=dict(color='black', family='Inter, Roboto, sans-serif'), tickfont=dict(color='black', family='Inter, Roboto, sans-serif')),
        yaxis=dict(title_font=dict(color='black', family='Inter, Roboto, sans-serif'), tickfont=dict(color='black', family='Inter, Roboto, sans-serif')),
        template='plotly_white',
        height=400,
        showlegend=True,
        font=dict(color='black', family='Inter, Roboto, sans-serif')
    )
    
    return apply_plotly_theme(fig)

def create_priority_actions_chart(priority_actions, timeline_months):
    """Create visual priority actions donut chart"""
    # Create phases with premium colors
    phase_colors = [COLORS["coral_warning"], COLORS["gold_pure"], COLORS["emerald_wealth"]]
    phase_names = ["Immediate Actions", "Short-term Goals", "Long-term Success"]
    
    actions_split = len(priority_actions) // 3 if len(priority_actions) >= 3 else 1
    
    # Calculate action counts for each phase
    phase_counts = []
    phase_labels = []
    phase_colors_final = []
    
    for i, (phase, color) in enumerate(zip(phase_names, phase_colors)):
        start_idx = i * actions_split
        end_idx = min(start_idx + actions_split, len(priority_actions))
        phase_actions = priority_actions[start_idx:end_idx]
        
        if phase_actions:  # Only add if there are actions in this phase
            phase_counts.append(len(phase_actions))
            phase_labels.append(phase)
            phase_colors_final.append(color)
    
    # Create donut chart
    fig = go.Figure(data=[go.Pie(
        labels=phase_labels,
        values=phase_counts,
        hole=0.4,  # Creates the donut hole
        marker=dict(colors=phase_colors_final, line=dict(color='white', width=2)),
        textinfo='label+value+percent',
        textposition='auto',
        textfont=dict(size=11, color='white'),
        hovertemplate='<b>%{label}</b><br>Actions: %{value}<br>Percentage: %{percent}<br><extra></extra>',
        showlegend=True
    )])
    
    # Add center text
    fig.add_annotation(
        text=f"<b>{sum(phase_counts)}</b><br>Total Actions",
        showarrow=False,
        font=dict(size=16, color=COLORS["charcoal_executive"]),
        x=0.5, y=0.5
    )
    
    fig.update_layout(
        title="Priority Actions Breakdown",
        title_font=dict(color='black', family='Source Sans Pro, Inter, sans-serif', size=16),
        template='plotly_white',
        height=350,
        showlegend=True,
        font=dict(color='black', family='Inter, Roboto, sans-serif'),
        legend=dict(
            orientation="v",
            yanchor="middle",
            y=0.5,
            xanchor="left",
            x=1.05
        )
    )
    
    return apply_plotly_theme(fig)

def create_dti_threshold_chart(df):
    """Create vertical bar chart for DTI threshold analysis"""
    services = ["Credit Card", "Mortgage", "Personal Loan"]
    thresholds = {
        "Credit Card": CC_REQUIREMENTS["maxDTI"], 
        "Mortgage": MTG_REQUIREMENTS["maxDTI"], 
        "Personal Loan": LOAN_REQUIREMENTS["maxDTI"]
    }
    
    fig = go.Figure()
    
    # Calculate average DTI for each service
    avg_dtis = []
    threshold_values = []
    colors = [COLORS["navy"], COLORS["teal"], COLORS["green"]]
    
    for service in services:
        service_data = df[df['service'] == service]
        if not service_data.empty:
            avg_dtis.append(service_data['dti'].mean())
        else:
            avg_dtis.append(0)
        threshold_values.append(thresholds[service])
    
    # Add average DTI bars
    fig.add_trace(go.Bar(
        x=services,
        y=avg_dtis,
        name='Average DTI',
        marker_color=colors,
        hovertemplate='<b>%{x}</b><br>Avg DTI: %{y:.1%}<br><extra></extra>'
    ))
    
    # Add threshold bars
    fig.add_trace(go.Bar(
        x=services,
        y=threshold_values,
        name='DTI Threshold',
        marker_color=COLORS["red"],
        opacity=0.6,
        hovertemplate='<b>%{x}</b><br>Max DTI: %{y:.1%}<br><extra></extra>'
    ))
    
    fig.update_layout(
        title="Average DTI vs DTI Requirements by Service",
        title_font=dict(color='black', family='Source Sans Pro, Inter, sans-serif', size=16),
        xaxis_title="Service Type",
        yaxis_title="Debt-to-Income Ratio",
        xaxis=dict(title_font=dict(color='black', family='Inter, Roboto, sans-serif'), tickfont=dict(color='black', family='Inter, Roboto, sans-serif')),
        yaxis=dict(tickformat='.0%', title_font=dict(color='black'), tickfont=dict(color='black')),
        template='plotly_white',
        height=450,
        barmode='group',
        font=dict(color='black', family='Inter, Roboto, sans-serif')
    )
    
    return apply_plotly_theme(fig)

def create_approval_rate_chart(df):
    """Create enhanced approval rate chart"""
    approval_rates = (df.assign(approved=(df["decision"]=="Approved").astype(int))
                     .groupby("service")["approved"].mean().reset_index())
    
    fig = go.Figure(data=[
        go.Bar(
            x=approval_rates['service'],
            y=approval_rates['approved'],
            marker_color=[COLORS["green"], COLORS["teal"], COLORS["navy"]],
            text=[f"{rate:.1%}" for rate in approval_rates['approved']],
            textposition='auto',
            hovertemplate='<b>%{x}</b><br>Approval Rate: %{y:.1%}<br><extra></extra>'
        )
    ])
    
    fig.update_layout(
        title="Approval Rates by Service",
        title_font=dict(color='black', family='Source Sans Pro, Inter, sans-serif', size=16),
        xaxis_title="Service Type",
        yaxis_title="Approval Rate",
        xaxis=dict(title_font=dict(color='black', family='Inter, Roboto, sans-serif'), tickfont=dict(color='black', family='Inter, Roboto, sans-serif')),
        yaxis=dict(tickformat='.0%', title_font=dict(color='black'), tickfont=dict(color='black')),
        template='plotly_white',
        height=400,
        font=dict(color='black', family='Inter, Roboto, sans-serif')
    )
    
    return apply_plotly_theme(fig)

def create_progress_chart(dates, scores, target=750, name="Customer"):
    """Create enhanced progress chart with trend arrow"""
    dates_parsed = []
    for date_str in dates:
        try:
            if '-' in date_str:
                dates_parsed.append(datetime.strptime(date_str.strip(), '%Y-%m'))
            else:
                dates_parsed.append(datetime.strptime(date_str.strip(), '%b %Y'))
        except:
            dates_parsed.append(None)
    
    fig = go.Figure()
    
    # Score bars with navy blue (matching your screenshot)
    fig.add_trace(go.Bar(
        x=[d.strftime('%b %Y') if d else f'Month {i+1}' for i, d in enumerate(dates_parsed)],
        y=scores,
        name='Monthly Score',
        marker_color=COLORS["navy_deep"],
        text=[f"{int(score)}" for score in scores],
        textposition='auto',
        hovertemplate='<b>%{x}</b><br>Credit Score: %{y}<br><extra></extra>'
    ))
    
    # Trend line with orange (matching your screenshot)
    fig.add_trace(go.Scatter(
        x=[d.strftime('%b %Y') if d else f'Month {i+1}' for i, d in enumerate(dates_parsed)],
        y=scores,
        mode='lines+markers',
        name='Trend',
        line=dict(color=COLORS["orange_energy"], width=4),
        marker=dict(size=10, color=COLORS["orange_energy"], line=dict(width=2, color="white"))
    ))
    
    # Target line with silver/gray (matching your screenshot)
    fig.add_hline(
        y=target,
        line_dash="dash",
        line_color=COLORS["silver_light"],
        annotation_text=f"Required Score: {target}",
        annotation_position="top right"
    )
    
    fig.update_layout(
        title=f"{name}'s Credit Score Progress",
        title_font=dict(color='black', family='Source Sans Pro, Inter, sans-serif', size=16),
        xaxis_title="Time Period",
        yaxis_title="Credit Score",
        xaxis=dict(title_font=dict(color='black', family='Inter, Roboto, sans-serif'), tickfont=dict(color='black', family='Inter, Roboto, sans-serif')),
        yaxis=dict(title_font=dict(color='black', family='Inter, Roboto, sans-serif'), tickfont=dict(color='black', family='Inter, Roboto, sans-serif')),
        template='plotly_white',
        height=500,
        showlegend=True,
        font=dict(color='black', family='Inter, Roboto, sans-serif')
    )
    
    return apply_plotly_theme(fig)

def simulate_manager_dataset(n=100, seed=7):
    """Generate realistic dataset for manager dashboard"""
    random.seed(seed)
    np.random.seed(seed)
    services = ["Credit Card", "Mortgage", "Personal Loan"]
    weights = [0.5, 0.25, 0.25]
    rows = []
    
    for _ in range(int(n)):
        svc = random.choices(services, weights=weights)[0]
        score = int(np.clip(np.random.normal(680, 60), 400, 850))
        income = float(np.clip(np.random.lognormal(mean=8.05, sigma=0.4), 1200, 22000))
        debt = float(np.clip(np.random.normal(income * 0.25, income * 0.15), 0, income*0.9))
        dti = debt / income if income else float("inf")
        
        if svc == "Credit Card":
            ok = (score >= CC_REQUIREMENTS["minScore"] and 
                  income >= CC_REQUIREMENTS["minIncome"] and 
                  dti < CC_REQUIREMENTS["maxDTI"])
        elif svc == "Mortgage":
            home_price = float(np.clip(np.random.normal(400000, 120000), 120000, 1200000))
            down_pct = float(np.clip(np.random.beta(2,6), 0.00, 0.4))
            emp_mo = int(np.clip(np.random.normal(30, 18), 0, 360))
            ltv = (home_price - home_price*down_pct)/home_price
            ok = (score >= MTG_REQUIREMENTS["minScore"] and 
                  dti <= MTG_REQUIREMENTS["maxDTI"] and 
                  down_pct >= MTG_REQUIREMENTS["minDownPct"] and 
                  emp_mo >= MTG_REQUIREMENTS["minEmploymentMonths"] and 
                  ltv <= MTG_REQUIREMENTS["maxLTV"])
        else:  # Personal Loan
            loan_amount = float(np.clip(np.random.normal(15000, 8000), 1000, 80000))
            cap = income * 12 * LOAN_REQUIREMENTS["maxIncomeRatio"]
            bk_years = int(np.clip(np.random.normal(8,4), 0, 50))
            ok = (score >= LOAN_REQUIREMENTS["minScore"] and 
                  income >= LOAN_REQUIREMENTS["minIncome"] and 
                  dti <= LOAN_REQUIREMENTS["maxDTI"] and 
                  loan_amount <= cap and 
                  bk_years >= LOAN_REQUIREMENTS["minBankruptcyYears"])
        
        rows.append({
            "service": svc, 
            "monthly_income": round(income, 2), 
            "credit_score": score, 
            "dti": round(dti, 3), 
            "decision": "Approved" if ok else "Declined"
        })
    
    return pd.DataFrame(rows)

# ---------------- Helper Functions ----------------
def get_base64_image(image_path):
    """Convert image to base64 string for embedding in HTML"""
    import base64
    try:
        with open(image_path, "rb") as img_file:
            return base64.b64encode(img_file.read()).decode()
    except FileNotFoundError:
        # Return empty string if image not found
        return ""

# ---------------- Streamlit App ----------------
def main():
    # Custom CSS for responsive header
    st.markdown("""
    <style>
    .header-container {
        display: flex;
        align-items: center;
        padding: 10px 0;
        margin-bottom: 20px;
    }
    .logo-container {
        flex-shrink: 0;
        margin-right: 20px;
    }
    .logo-container img {
        max-width: 120px;
        height: auto;
        object-fit: contain;
    }
    .title-container {
        flex-grow: 1;
    }
    .main-title {
        color: #1e3a8a;
        margin-bottom: 5px;
        font-size: 2.5rem;
        font-weight: 600;
        line-height: 1.2;
    }
    .subtitle {
        color: #007a33;
        font-style: italic;
        margin-top: 0px;
        font-size: 1.1rem;
        opacity: 0.8;
    }
    @media (max-width: 768px) {
        .header-container {
            flex-direction: column;
            text-align: center;
        }
        .logo-container {
            margin-right: 0;
            margin-bottom: 15px;
        }
        .logo-container img {
            max-width: 100px;
        }
        .main-title {
            font-size: 2rem;
        }
        .subtitle {
            font-size: 1rem;
        }
    }
    @media (max-width: 480px) {
        .logo-container img {
            max-width: 80px;
        }
        .main-title {
            font-size: 1.5rem;
        }
        .subtitle {
            font-size: 0.9rem;
        }
    }
    </style>
    """, unsafe_allow_html=True)
    
    # Header with logo and title - using responsive layout
    try:
        # Try base64 embedded approach for better performance
        logo_base64 = get_base64_image("attached_assets/generated_images/Accelera_Financial_professional_logo_02bc75e0.png")
        if logo_base64:
            st.markdown("""
            <div class="header-container">
                <div class="logo-container">
                    <img src="data:image/png;base64,{}" alt="Accelera Financial Logo">
                </div>
                <div class="title-container">
                    <h1 class="main-title">Accelera Financial Portal</h1>
                    <p class="subtitle">Credit approvals with instant, transparent insights</p>
                </div>
            </div>
            """.format(logo_base64), unsafe_allow_html=True)
        else:
            # Fallback to Streamlit columns if base64 fails
            raise FileNotFoundError
    except:
        # Fallback header layout using Streamlit native components
        header_col1, header_col2 = st.columns([1, 4])
        with header_col1:
            st.image("attached_assets/generated_images/Accelera_Financial_professional_logo_02bc75e0.png", width=120)
        with header_col2:
            st.markdown("""
            <div style='padding-top: 15px;'>
                <h1 style='color: #1e3a8a; margin-bottom: 5px; font-size: 2.5rem; font-weight: 600;'>Accelera Financial Portal</h1>
                <p style='color: #6b7280; font-style: italic; margin-top: 0px; font-size: 1.1rem; opacity: 0.8;'>Advanced Credit Decisions • Interactive Analytics • Professional Insights</p>
            </div>
            """, unsafe_allow_html=True)
    
    # Sidebar for navigation - Make it more prominent
    with st.sidebar:
        st.markdown("## Navigation")
        st.markdown("---")
        tab_selection = st.selectbox(
            "**Choose Section:**",
            ["Customer Applications", "Our Services", "Personal Progress Tracker", "Manager Dashboard", "Requirements Overview"],
            help="Select a section to navigate to different parts of the application"
        )
        st.markdown("---")
        if tab_selection != "Customer Applications":
            st.info(f"📍 Currently viewing: **{tab_selection}**")
    
    if tab_selection == "Customer Applications":
        customer_applications_tab()
    elif tab_selection == "Our Services":
        our_services_tab()
    elif tab_selection == "Personal Progress Tracker":
        progress_tracker_tab()
    elif tab_selection == "Manager Dashboard":
        manager_dashboard_tab()
    elif tab_selection == "Requirements Overview":
        requirements_overview_tab()


def customer_applications_tab():
    st.header("Customer Application Portal")
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.subheader("Application Details")
        name = st.text_input("Full Name", value="Alex Applicant")
        service = st.selectbox("Service Type", ["Credit Card", "Mortgage", "Personal Loan"])
        
        if service == "Credit Card":
            email = st.text_input("Email Address", value="alex@example.com", key="cc_email")
            score = st.slider("Credit Score", 300, 850, 700, key="cc_score")
            income = st.slider("Monthly Income (USD)", 0, 20000, 4500, step=100, key="cc_income")
            debt = st.slider("Monthly Debt (USD)", 0, min(15000, int(income * 0.8)), 1200, step=100, key="cc_debt")
            delinquency_choice = st.radio(
                "60+ day delinquency in last 12 months?", 
                ["No", "Yes"], 
                index=0, 
                horizontal=True
            )
            delinquency = (delinquency_choice == "Yes")
            
            if st.button("Process Credit Card Application", type="primary"):
                ok, reasons, metrics = decide_credit_card(email, score, income, debt, delinquency)
                
                with col2:
                    # Check borderline status
                    borderline = check_borderline_status("Credit Card", metrics, CC_REQUIREMENTS)
                    
                    if ok:
                        qualified_tier = metrics.get("qualified_tier")
                        if qualified_tier:
                            card_info = CREDIT_CARD_TYPES[qualified_tier]
                            st.success(f"✅ APPLICATION APPROVED")
                            st.markdown(f"### {card_info['icon']} <span class='card-name'>**{qualified_tier} Credit Card**</span>", unsafe_allow_html=True)
                            st.markdown(f"*{card_info['description']}*")
                            st.markdown("**Key Benefits:**")
                            for benefit in card_info['benefits']:
                                st.markdown(f"• {benefit}")
                        else:
                            st.success("✅ APPLICATION APPROVED")
                    elif borderline["is_borderline"]:
                        st.warning("⚠️ CONDITIONAL APPROVAL AVAILABLE")
                        st.subheader("Conditional Approval Terms")
                        for condition in borderline["conditions"]:
                            st.write(f"• {condition}")
                    else:
                        st.error("❌ APPLICATION DECLINED")
                    
                    # Generate personalized feedback
                    feedback = generate_personalized_feedback(
                        "Credit Card", metrics, CC_REQUIREMENTS, ok, name, 
                        "March 20, 2025" if delinquency else None
                    )
                    
                    # Rich Detailed Analysis with Income Analysis
                    st.subheader("Detailed Analysis")
                    
                    # Display the rich personalized detailed analysis that includes Income Analysis
                    for analysis_item in feedback["detailed_analysis"]:
                        st.markdown(md_safe(analysis_item))
                        st.write("")
                    
                    # Individual Charts Section
                    st.subheader("Individual Metric Analysis")
                    
                    # Individual Credit Score Chart
                    fig_score = create_individual_credit_score_chart(
                        score, CC_REQUIREMENTS["minScore"], "Credit Card"
                    )
                    st.plotly_chart(fig_score, use_container_width=True)
                    # Individual Income Chart
                    fig_income = create_individual_income_chart(
                        income, CC_REQUIREMENTS["minIncome"], "Credit Card"
                    )
                    st.plotly_chart(fig_income, use_container_width=True)
                    # DTI Pie Chart
                    fig_dti = create_dti_pie_chart(
                        income, debt, CC_REQUIREMENTS["maxDTI"], "Credit Card"
                    )
                    st.plotly_chart(fig_dti, use_container_width=True)
                    # Improvement Plan (if not approved)
                    if not ok:
                        st.subheader("Your Improvement Plan")
                        st.markdown(f"**Timeline to Approval:** {feedback['timeline']}")
                        
                        # Parse timeline months for chart
                        timeline_str = feedback['timeline'].lower()
                        if "months" in timeline_str:
                            try:
                                timeline_months = int(''.join(filter(str.isdigit, timeline_str)))
                            except:
                                timeline_months = 6  # default fallback
                        else:
                            timeline_months = 6  # default fallback
                        
                        # Visual Timeline Chart
                        fig_timeline = create_improvement_timeline_chart(
                            timeline_months, 
                            score, 
                            CC_REQUIREMENTS["minScore"],
                            feedback["improvement_plan"]
                        )
                        st.plotly_chart(fig_timeline, use_container_width=True)
                        # Detailed Improvement Steps - Clean Final Version
                        if feedback.get("improvement_plan") and len(feedback["improvement_plan"]) > 0:
                            st.subheader("📈 Detailed Improvement Steps")
                            
                            for idx, plan_item in enumerate(feedback["improvement_plan"], 1):
                                st.info(f"**Step {idx}:** {plan_item}")
                        
                        # Priority Actions Roadmap - Clean Final Version
                        if feedback.get("priority_actions") and len(feedback["priority_actions"]) > 0:
                            st.subheader("🎯 Priority Actions Roadmap")
                            
                            for idx, action in enumerate(feedback["priority_actions"], 1):
                                # Determine phase and color
                                total_actions = len(feedback["priority_actions"])
                                if idx <= total_actions // 3 or total_actions <= 3:
                                    phase_emoji = "🚨"
                                    phase_name = "IMMEDIATE"
                                elif idx <= 2 * total_actions // 3:
                                    phase_emoji = "⏰"
                                    phase_name = "SHORT-TERM"
                                else:
                                    phase_emoji = "🎯"
                                    phase_name = "LONG-TERM"
                                
                                # Extract title and description
                                if '**' in action and ':' in action:
                                    title = action.split(':', 1)[0].replace('**', '').strip()
                                    description = action.split(':', 1)[1].strip()
                                    st.success(f"**{phase_emoji} {phase_name} - {title}**")
                                    st.write(description)
                                else:
                                    st.success(f"**{phase_emoji} {phase_name} - Action {idx}**")
                                    st.write(action)
        
        elif service == "Mortgage":
            score = st.slider("Credit Score", 300, 850, 700, key="mtg_score")
            income = st.slider("Monthly Income (USD)", 0, 20000, 5000, step=100, key="mtg_income")
            debt = st.slider("Monthly Debt (USD)", 0, min(15000, int(income * 0.8)), 1500, step=100, key="mtg_debt")
            home_price = st.slider("Home Price (USD)", 50000, 1500000, 400000, step=1000, key="mtg_home_price")
            down_payment = st.slider("Down Payment (USD)", 0, 500000, 30000, step=1000, key="mtg_down_payment")
            employment_months = st.slider("Employment History (months)", 0, 360, 18, key="mtg_employment")
            
            if st.button("Process Mortgage Application", type="primary"):
                ok, reasons, metrics = decide_mortgage(score, income, debt, home_price, down_payment, employment_months)
                
                with col2:
                    # Check borderline status
                    borderline = check_borderline_status("Mortgage", metrics, MTG_REQUIREMENTS)
                    
                    if ok:
                        st.success("✅ MORTGAGE APPROVED")
                    elif borderline["is_borderline"]:
                        st.warning("⚠️ CONDITIONAL APPROVAL AVAILABLE")
                        st.subheader("Conditional Approval Terms")
                        for condition in borderline["conditions"]:
                            st.write(f"• {condition}")
                    else:
                        st.error("❌ MORTGAGE DECLINED")
                    
                    # Generate detailed mortgage feedback
                    st.subheader("Detailed Analysis")
                    score_gap = max(0, MTG_REQUIREMENTS["minScore"] - score)
                    dti_excess = max(0, metrics["dti"] - MTG_REQUIREMENTS["maxDTI"])
                    down_gap = max(0, MTG_REQUIREMENTS["minDownPct"] - metrics["down_pct"])
                    ltv_excess = max(0, metrics["ltv"] - MTG_REQUIREMENTS["maxLTV"])
                    employment_gap = max(0, MTG_REQUIREMENTS["minEmploymentMonths"] - employment_months)
                    
                    st.markdown(md_safe(f"**Credit Score Assessment**: Your score of {score} {'meets' if score >= MTG_REQUIREMENTS['minScore'] else 'falls short of'} the minimum requirement of {MTG_REQUIREMENTS['minScore']}{' by ' + str(score_gap) + ' points' if score_gap > 0 else ''}."))
                    st.write("")
                    st.markdown(md_safe(f"**Debt-to-Income Analysis**: Your DTI of {pct(metrics['dti'])} {'is within' if metrics['dti'] <= MTG_REQUIREMENTS['maxDTI'] else 'exceeds'} our maximum allowable DTI of {pct(MTG_REQUIREMENTS['maxDTI'])}{' by ' + pct(dti_excess) if dti_excess > 0 else ''}."))
                    st.write("")
                    st.markdown(md_safe(f"**Down Payment Evaluation**: Your {pct(metrics['down_pct'])} down payment {'meets' if metrics['down_pct'] >= MTG_REQUIREMENTS['minDownPct'] else 'is below'} our minimum requirement of {pct(MTG_REQUIREMENTS['minDownPct'])}{' by ' + pct(down_gap) if down_gap > 0 else ''}."))
                    st.write("")
                    st.markdown(md_safe(f"**Loan-to-Value Assessment**: Your LTV of {pct(metrics['ltv'])} {'is within' if metrics['ltv'] <= MTG_REQUIREMENTS['maxLTV'] else 'exceeds'} our maximum allowable LTV of {pct(MTG_REQUIREMENTS['maxLTV'])}{' by ' + pct(ltv_excess) if ltv_excess > 0 else ''}."))
                    st.write("")
                    st.markdown(md_safe(f"**Employment History Verification**: {employment_months} months {'meets' if employment_months >= MTG_REQUIREMENTS['minEmploymentMonths'] else 'falls short of'} our minimum requirement of {MTG_REQUIREMENTS['minEmploymentMonths']} months{' by ' + str(employment_gap) + ' months' if employment_gap > 0 else ''}."))
                    st.write("")
                    st.markdown("**Property Financing Details:**")
                    st.write(f"Financing: {currency(home_price - down_payment)}")
                    st.write(f"Home price: {currency(home_price)}")
                    st.write(f"Down payment: {currency(down_payment)} ({pct(metrics['down_pct'])} down)")
                    st.write("")
                    st.markdown(f"**Risk Assessment**: Based on your profile, you present {'Low' if ok else 'Moderate to High'} risk for mortgage approval with current lending criteria.")
                    
                    # Individual Charts Section for Mortgage
                    st.subheader("Individual Metric Analysis")
                    
                    # Individual Credit Score Chart
                    fig_score = create_individual_credit_score_chart(
                        score, MTG_REQUIREMENTS["minScore"], "Mortgage"
                    )
                    st.plotly_chart(fig_score, use_container_width=True)
                    # DTI Pie Chart
                    fig_dti = create_dti_pie_chart(
                        income, debt, MTG_REQUIREMENTS["maxDTI"], "Mortgage"
                    )
                    st.plotly_chart(fig_dti, use_container_width=True)
                    # Down Payment Percentage Chart
                    fig_down = go.Figure()
                    fig_down.add_trace(go.Bar(
                        name='Your Down Payment',
                        x=['Down Payment %'],
                        y=[metrics["down_pct"]*100],
                        marker_color=COLORS["green"],
                        text=[f"{metrics['down_pct']:.1%}"],
                        textposition='inside',
                        hovertemplate='<b>Your Down Payment</b><br>Percentage: %{y:.1f}%<br><extra></extra>'
                    ))
                    
                    fig_down.add_trace(go.Bar(
                        name='Required Down Payment',
                        x=['Down Payment %'],
                        y=[MTG_REQUIREMENTS["minDownPct"]*100],
                        marker_color=COLORS["blue_gray"],
                        text=[f"{MTG_REQUIREMENTS['minDownPct']:.1%}"],
                        textposition='inside',
                        hovertemplate='<b>Required</b><br>Minimum: %{y:.1f}%<br><extra></extra>'
                    ))
                    
                    fig_down.update_layout(
                        title=f"Down Payment Analysis - Mortgage<br><sub>{currency(down_payment)} of {currency(home_price)}</sub>",
                        xaxis_title="Metric",
                        yaxis_title="Down Payment Percentage",
                        barmode='group',
                        template='plotly_white',
                        height=400
                    )
                    st.plotly_chart(fig_down, use_container_width=True)
                    # LTV Analysis Chart
                    fig_ltv = go.Figure()
                    fig_ltv.add_trace(go.Bar(
                        name='Your LTV',
                        x=['Loan-to-Value %'],
                        y=[metrics["ltv"]*100],
                        marker_color=COLORS["orange"] if metrics["ltv"] > MTG_REQUIREMENTS["maxLTV"] else COLORS["green"],
                        text=[f"{metrics['ltv']:.1%}"],
                        textposition='inside',
                        hovertemplate='<b>Your LTV</b><br>Ratio: %{y:.1f}%<br><extra></extra>'
                    ))
                    
                    fig_ltv.add_trace(go.Bar(
                        name='Maximum LTV',
                        x=['Loan-to-Value %'],
                        y=[MTG_REQUIREMENTS["maxLTV"]*100],
                        marker_color=COLORS["red"],
                        text=[f"{MTG_REQUIREMENTS['maxLTV']:.1%}"],
                        textposition='inside',
                        hovertemplate='<b>Maximum Allowed</b><br>LTV: %{y:.1f}%<br><extra></extra>'
                    ))
                    
                    fig_ltv.update_layout(
                        title=f"Loan-to-Value Analysis<br><sub>Financing {currency(home_price - down_payment)}</sub>",
                        xaxis_title="Metric",
                        yaxis_title="LTV Percentage",
                        barmode='group',
                        template='plotly_white',
                        height=400
                    )
                    st.plotly_chart(fig_ltv, use_container_width=True)
                    
                    # Generate personalized mortgage feedback with improvement roadmap
                    feedback = generate_personalized_feedback(
                        "Mortgage", metrics, MTG_REQUIREMENTS, ok, name
                    )
                    
                    # Display improvement roadmap for declined mortgages
                    if not ok:
                        st.subheader("Your Mortgage Improvement Plan")
                        st.markdown(f"**Timeline to Approval:** {feedback['timeline']}")
                        
                        # Detailed Improvement Steps - Clean Final Version
                        if feedback.get("priority_actions") and len(feedback["priority_actions"]) > 0:
                            st.subheader("📈 Detailed Improvement Steps")
                            
                            for idx, action in enumerate(feedback["priority_actions"], 1):
                                st.info(f"**Step {idx}:** {md_safe(action)}")
                        
                        # Priority Actions Roadmap - Clean Final Version
                        if feedback.get("priority_actions") and len(feedback["priority_actions"]) > 0:
                            st.subheader("🎯 Priority Actions Roadmap")
                            
                            for idx, action in enumerate(feedback["priority_actions"], 1):
                                # Determine phase and color
                                total_actions = len(feedback["priority_actions"])
                                if idx <= total_actions // 3 or total_actions <= 3:
                                    phase_emoji = "🚨"
                                    phase_name = "IMMEDIATE"
                                elif idx <= 2 * total_actions // 3:
                                    phase_emoji = "⏰"
                                    phase_name = "SHORT-TERM"
                                else:
                                    phase_emoji = "🎯"
                                    phase_name = "LONG-TERM"
                                
                                st.success(f"**{phase_emoji} {phase_name} - Action {idx}**")
                                st.write(action)
        
        elif service == "Personal Loan":
            score = st.slider("Credit Score", 300, 850, 720, key="loan_score")
            income = st.slider("Monthly Income (USD)", 0, 20000, 4500, step=100, key="loan_income")
            debt = st.slider("Monthly Debt (USD)", 0, min(15000, int(income * 0.8)), 900, step=100, key="loan_debt")
            loan_amount = st.slider("Requested Loan Amount (USD)", 1000, 100000, 8000, step=500, key="loan_amount")
            bankruptcy_years = st.slider("Years Since Bankruptcy", 0, 15, 10, key="loan_bankruptcy")
            loan_purpose = st.selectbox("Loan Purpose", 
                                      ["Debt Consolidation", "Home Improvement", "Medical Expenses", "Business Investment", "Other"], 
                                      index=0, key="loan_purpose")
            
            if st.button("Process Personal Loan Application", type="primary"):
                ok, reasons, metrics = decide_loan(score, income, debt, loan_amount, bankruptcy_years)
                
                
                with col2:
                    # Check borderline status
                    borderline = check_borderline_status("Personal Loan", metrics, LOAN_REQUIREMENTS)
                    
                    if ok:
                        st.success("✅ PERSONAL LOAN APPROVED")
                        st.markdown("**Congratulations!** Your loan application has been approved.")
                    elif borderline["is_borderline"]:
                        st.warning("⚠️ CONDITIONAL APPROVAL AVAILABLE")
                        st.subheader("Conditional Approval Terms")
                        for condition in borderline["conditions"]:
                            st.write(f"• {condition}")
                    else:
                        st.error("❌ PERSONAL LOAN DECLINED")
                        st.markdown("**Reason for Decline:**")
                        for reason in reasons:
                            st.write(f"• {md_safe(reason)}")
                    
                    # Generate detailed personal loan feedback
                    st.subheader("Detailed Analysis")
                    score_gap = max(0, LOAN_REQUIREMENTS["minScore"] - score)
                    income_gap = max(0, LOAN_REQUIREMENTS["minIncome"] - income)
                    dti_excess = max(0, metrics["dti"] - LOAN_REQUIREMENTS["maxDTI"])
                    loan_over_cap = max(0, loan_amount - metrics["cap"])
                    bankruptcy_gap = max(0, LOAN_REQUIREMENTS["minBankruptcyYears"] - bankruptcy_years)
                    
                    st.markdown(md_safe(f"**Credit Score Assessment**: Your score of {score} {'meets' if score >= LOAN_REQUIREMENTS['minScore'] else 'falls short of'} the minimum requirement of {LOAN_REQUIREMENTS['minScore']}{' by ' + str(score_gap) + ' points' if score_gap > 0 else ''}."))
                    st.write("")
                    st.markdown(md_safe(f"**Debt-to-Income Analysis**: Your DTI of {pct(metrics['dti'])} {'is within' if metrics['dti'] <= LOAN_REQUIREMENTS['maxDTI'] else 'exceeds'} our maximum allowable DTI of {pct(LOAN_REQUIREMENTS['maxDTI'])}{' by ' + pct(dti_excess) if dti_excess > 0 else ''}."))
                    st.write("")
                    st.markdown("**Loan Amount vs Capacity:**")
                    st.write(f"Requesting: {currency(loan_amount)}")
                    st.write(f"Your borrowing capacity: {currency(metrics['cap'])} (30% of annual income)")
                    if loan_amount <= metrics['cap']:
                        st.write("Status: Within capacity")
                    else:
                        st.write(f"Status: Exceeds capacity by {currency(loan_over_cap)}")
                    st.write("")
                    st.markdown(f"**Bankruptcy History Verification**: {bankruptcy_years} years since bankruptcy {'meets' if bankruptcy_years >= LOAN_REQUIREMENTS['minBankruptcyYears'] else 'falls short of'} our minimum requirement of {LOAN_REQUIREMENTS['minBankruptcyYears']} years{' by ' + str(bankruptcy_gap) + ' years' if bankruptcy_gap > 0 else ''}.")
                    st.write("")
                    st.markdown(f"**Loan Purpose Assessment**: {loan_purpose} - {'appropriate use of personal loan funds' if loan_purpose in ['Debt Consolidation', 'Home Improvement', 'Medical Expenses'] else 'standard personal loan application'}.")
                    st.write("")
                    st.markdown(f"**Risk Assessment**: Based on your profile, you present {'Low' if ok else 'Moderate to High'} risk for personal loan approval with current lending criteria.")
                    
                    # Individual Charts Section for Personal Loan
                    st.subheader("Individual Metric Analysis")
                    
                    # Individual Credit Score Chart
                    fig_score = create_individual_credit_score_chart(
                        score, LOAN_REQUIREMENTS["minScore"], "Personal Loan"
                    )
                    st.plotly_chart(fig_score, use_container_width=True)
                    # Individual Income Chart
                    fig_income = create_individual_income_chart(
                        income, LOAN_REQUIREMENTS["minIncome"], "Personal Loan"
                    )
                    st.plotly_chart(fig_income, use_container_width=True)
                    # DTI Pie Chart
                    fig_dti = create_dti_pie_chart(
                        income, debt, LOAN_REQUIREMENTS["maxDTI"], "Personal Loan"
                    )
                    st.plotly_chart(fig_dti, use_container_width=True)
                    # Loan Amount vs Capacity Chart
                    fig_loan = go.Figure()
                    fig_loan.add_trace(go.Bar(
                        name='Requested Loan',
                        x=['Loan Amount'],
                        y=[loan_amount],
                        marker_color=COLORS["orange"] if loan_amount > metrics["cap"] else COLORS["green"],
                        text=[f"{currency(loan_amount)}"],
                        textposition='inside',
                        textfont=dict(color='white', size=12),
                        hovertemplate='<b>Requested Loan</b><br>Amount: %{y}<br><extra></extra>'
                    ))
                    
                    fig_loan.add_trace(go.Bar(
                        name='Borrowing Capacity',
                        x=['Loan Amount'],
                        y=[metrics["cap"]],
                        marker_color=COLORS["blue_gray"],
                        text=[f"{currency(metrics['cap'])}"],
                        textposition='inside',
                        textfont=dict(color='white', size=12),
                        hovertemplate='<b>Your Capacity</b><br>Maximum: %{y}<br><extra></extra>'
                    ))
                    
                    fig_loan.update_layout(
                        title=f"Loan Amount Analysis<br><sub>30% of {currency(income * 12)} annual income</sub>",
                        xaxis_title="Metric",
                        yaxis_title="Loan Amount (USD)",
                        barmode='group',
                        template='plotly_white',
                        height=400
                    )
                    st.plotly_chart(fig_loan, use_container_width=True)
                    
                    # Generate personalized personal loan feedback with improvement roadmap
                    feedback = generate_personalized_feedback(
                        "Personal Loan", metrics, LOAN_REQUIREMENTS, ok, name
                    )
                    
                    # Display improvement roadmap for declined personal loans
                    if not ok:
                        st.subheader("Your Personal Loan Improvement Plan")
                        st.markdown(f"**Timeline to Approval:** {feedback['timeline']}")
                        
                        # Detailed Improvement Steps - Clean Final Version
                        if feedback.get("priority_actions") and len(feedback["priority_actions"]) > 0:
                            st.subheader("📈 Detailed Improvement Steps")
                            
                            for idx, action in enumerate(feedback["priority_actions"], 1):
                                st.info(f"**Step {idx}:** {md_safe(action)}")
                        
                        # Priority Actions Roadmap - Clean Final Version
                        if feedback.get("priority_actions") and len(feedback["priority_actions"]) > 0:
                            st.subheader("🎯 Priority Actions Roadmap")
                            
                            for idx, action in enumerate(feedback["priority_actions"], 1):
                                # Determine phase and color
                                total_actions = len(feedback["priority_actions"])
                                if idx <= total_actions // 3 or total_actions <= 3:
                                    phase_emoji = "🚨"
                                    phase_name = "IMMEDIATE"
                                elif idx <= 2 * total_actions // 3:
                                    phase_emoji = "⏰"
                                    phase_name = "SHORT-TERM"
                                else:
                                    phase_emoji = "🎯"
                                    phase_name = "LONG-TERM"
                                
                                st.success(f"**{phase_emoji} {phase_name} - Action {idx}**")
                                st.write(action)

def our_services_tab():
    st.header("💼 Our Financial Services")
    st.markdown("Comprehensive financial products designed to meet your unique needs")
    
    # Services Overview Diagram
    st.markdown("## 📊 Services Overview Diagram")
    
    # Create the main services diagram
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div style="background: linear-gradient(135deg, #3b82f6, #1d4ed8); padding: 20px; border-radius: 12px; color: white; text-align: center; margin-bottom: 20px;">
            <h3 style="margin: 0; color: white;">💳 CREDIT CARDS</h3>
            <p style="margin: 10px 0; opacity: 0.9;">4 Tier System</p>
        </div>
        """, unsafe_allow_html=True)
        
        # Credit Card Tiers
        for tier, details in CREDIT_CARD_TYPES.items():
            st.markdown(f"""
            <div style="background: white; border-left: 4px solid #3b82f6; padding: 12px; margin: 8px 0; border-radius: 8px; box-shadow: 0 2px 4px rgba(0,0,0,0.1);">
                <strong>{details['icon']} <span class='card-name'>{tier}</span></strong><br>
                <small>{details['description']}</small><br>
                <small style="color: #6b7280;">Score: {details['minScore']}+ | Income: ${details['minIncome']:,.0f}+</small>
            </div>
            """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div style="background: linear-gradient(135deg, #10b981, #047857); padding: 20px; border-radius: 12px; color: white; text-align: center; margin-bottom: 20px;">
            <h3 style="margin: 0; color: white;">💰 PERSONAL LOANS</h3>
            <p style="margin: 10px 0; opacity: 0.9;">Unsecured Financing</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown(f"""
        <div style="background: white; border-left: 4px solid #10b981; padding: 15px; margin: 8px 0; border-radius: 8px; box-shadow: 0 2px 4px rgba(0,0,0,0.1);">
            <strong>Requirements:</strong><br>
            • Credit Score: {LOAN_REQUIREMENTS['minScore']}+<br>
            • Income: ${LOAN_REQUIREMENTS['minIncome']:,.0f}+<br>
            • Max DTI: {LOAN_REQUIREMENTS['maxDTI']*100:.0f}%<br>
            • No bankruptcy in {LOAN_REQUIREMENTS['minBankruptcyYears']} years<br><br>
            <strong>Benefits:</strong><br>
            • No collateral required<br>
            • Fixed interest rates<br>
            • Flexible 2-7 year terms<br>
            • Quick approval process
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div style="background: linear-gradient(135deg, #dc2626, #991b1b); padding: 20px; border-radius: 12px; color: white; text-align: center; margin-bottom: 20px;">
            <h3 style="margin: 0; color: white;">🏡 MORTGAGE LOANS</h3>
            <p style="margin: 10px 0; opacity: 0.9;">Home Financing</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown(f"""
        <div style="background: white; border-left: 4px solid #dc2626; padding: 15px; margin: 8px 0; border-radius: 8px; box-shadow: 0 2px 4px rgba(0,0,0,0.1);">
            <strong>Requirements:</strong><br>
            • Credit Score: {MTG_REQUIREMENTS['minScore']}+<br>
            • Max DTI: {MTG_REQUIREMENTS['maxDTI']*100:.0f}%<br>
            • Min Down Payment: {MTG_REQUIREMENTS['minDownPct']*100:.0f}%<br>
            • Employment: {MTG_REQUIREMENTS['minEmploymentMonths']}+ months<br><br>
            <strong>Benefits:</strong><br>
            • Competitive rates<br>
            • 15-30 year terms<br>
            • No prepayment penalties<br>
            • First-time buyer programs
        </div>
        """, unsafe_allow_html=True)
    
    # Summary Statistics
    st.markdown("---")
    st.markdown("### 📈 Service Statistics")
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Credit Card Tiers", "4", "Basic to Platinum")
    with col2:
        st.metric("Lowest Credit Score", "580", "Basic Card")
    with col3:
        st.metric("Highest Cashback", "4%", "Platinum Card")
    with col4:
        st.metric("Loan Terms", "2-7 Years", "Personal Loans")
    
    st.markdown("---")
    
    # Create 3 main sections: Credit Cards, Loans, Mortgages
    credit_cards_tab, loans_tab, mortgages_tab = st.tabs(["💳 Credit Cards", "💰 Personal Loans", "🏡 Mortgages"])
    
    # Credit Cards Section - Display all 4 types
    with credit_cards_tab:
        st.markdown("Choose from our range of credit cards, each designed for different financial profiles:")
        
        # Display all 4 credit card types in a grid
        col1, col2 = st.columns(2)
        
        # Basic and Classic cards in first row
        with col1:
            basic_card = CREDIT_CARD_TYPES["Basic"]
            st.markdown(f"### {basic_card['icon']} Basic Credit Card")
            st.markdown(f"*{basic_card['description']}*")
            st.markdown("**Requirements:**")
            st.markdown(f"• Credit Score: {basic_card['minScore']}+")
            st.markdown(f"• Monthly Income: {currency(basic_card['minIncome'])}+")
            st.markdown(f"• Max DTI: {pct(basic_card['maxDTI'])}")
            st.markdown("• No recent 60+ day delinquencies")
            st.markdown("**Benefits:**")
            for benefit in basic_card['benefits']:
                st.markdown(f"• {benefit}")
            
            st.markdown("---")
            
            prime_card = CREDIT_CARD_TYPES["Prime"]
            st.markdown(f"### {prime_card['icon']} Prime Credit Card")
            st.markdown(f"*{prime_card['description']}*")
            st.markdown("**Requirements:**")
            st.markdown(f"• Credit Score: {prime_card['minScore']}+")
            st.markdown(f"• Monthly Income: {currency(prime_card['minIncome'])}+")
            st.markdown(f"• Max DTI: {pct(prime_card['maxDTI'])}")
            st.markdown("• No recent 60+ day delinquencies")
            st.markdown("**Benefits:**")
            for benefit in prime_card['benefits']:
                st.markdown(f"• {benefit}")
        
        with col2:
            classic_card = CREDIT_CARD_TYPES["Classic"]
            st.markdown(f"### {classic_card['icon']} <span class='card-name'>Classic Credit Card</span>", unsafe_allow_html=True)
            st.markdown(f"*{classic_card['description']}*")
            st.markdown("**Requirements:**")
            st.markdown(md_safe(f"• Credit Score: {classic_card['minScore']}+"))
            st.markdown(md_safe(f"• Monthly Income: {currency(classic_card['minIncome'])}+"))
            st.markdown(md_safe(f"• Max DTI: {pct(classic_card['maxDTI'])}"))
            st.markdown("• No recent 60+ day delinquencies")
            st.markdown("**Benefits:**")
            for benefit in classic_card['benefits']:
                st.markdown(f"• {benefit}")
            
            st.markdown("---")
            
            platinum_card = CREDIT_CARD_TYPES["Platinum"]
            st.markdown(f"### {platinum_card['icon']} <span class='card-name'>Platinum Credit Card</span>", unsafe_allow_html=True)
            st.markdown(f"*{platinum_card['description']}*")
            st.markdown("**Requirements:**")
            st.markdown(md_safe(f"• Credit Score: {platinum_card['minScore']}+"))
            st.markdown(md_safe(f"• Monthly Income: {currency(platinum_card['minIncome'])}+"))
            st.markdown(md_safe(f"• Max DTI: {pct(platinum_card['maxDTI'])}"))
            st.markdown("• No recent 60+ day delinquencies")
            st.markdown("**Benefits:**")
            for benefit in platinum_card['benefits']:
                st.markdown(f"• {benefit}")
    
    # Personal Loans Section
    with loans_tab:
        st.markdown("Flexible financing for life's opportunities and unexpected expenses")
        
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("### Requirements")
            st.markdown(md_safe(f"• Credit Score: {LOAN_REQUIREMENTS['minScore']}+"))
            st.markdown(md_safe(f"• Monthly Income: {currency(LOAN_REQUIREMENTS['minIncome'])}+"))
            st.markdown(md_safe(f"• Max DTI: {pct(LOAN_REQUIREMENTS['maxDTI'])}"))
            st.markdown(md_safe(f"• Max Income Ratio: {pct(LOAN_REQUIREMENTS['maxIncomeRatio'])}"))
            st.markdown(md_safe(f"• No bankruptcy in last {LOAN_REQUIREMENTS['minBankruptcyYears']} years"))
        
        with col2:
            st.markdown("### Benefits")
            st.markdown("• No collateral required")
            st.markdown("• Fixed interest rates")
            st.markdown("• Flexible terms (2-7 years)")
            st.markdown("• Quick approval process")
            st.markdown("• Use for any purpose")
            st.markdown("• Early payoff options")
    
    # Mortgages Section
    with mortgages_tab:
        st.markdown("Make your homeownership dreams a reality with our competitive mortgage options")
        
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("### Requirements")
            st.markdown(md_safe(f"• Credit Score: {MTG_REQUIREMENTS['minScore']}+"))
            st.markdown(md_safe(f"• Max DTI: {pct(MTG_REQUIREMENTS['maxDTI'])}"))
            st.markdown(md_safe(f"• Min Down Payment: {pct(MTG_REQUIREMENTS['minDownPct'])}"))
            st.markdown(md_safe(f"• Employment: {MTG_REQUIREMENTS['minEmploymentMonths']} months+"))
            st.markdown(md_safe(f"• Max LTV: {pct(MTG_REQUIREMENTS['maxLTV'])}"))
        
        with col2:
            st.markdown("### Benefits")
            st.markdown("• Competitive interest rates")
            st.markdown("• Flexible repayment terms (15-30 years)")
            st.markdown("• No prepayment penalties")
            st.markdown("• First-time buyer programs available")
            st.markdown("• Refinancing options")
            st.markdown("• Dedicated mortgage specialist")
    
    # Call-to-Action
    st.markdown("---")
    st.markdown("### 🚀 Ready to Get Started?")
    st.markdown("Visit our **Customer Applications** section to apply for any of these products and receive personalized guidance throughout the process.")

def progress_tracker_tab():
    st.header("Personal Progress Tracker")
    st.markdown("Track your credit score improvement journey with automated timeline generation")
    
    # Card-based Input Layout
    col1, col2 = st.columns([1, 1])
    
    with col1:
        # Goal Setting Card
        with st.container():
            st.markdown("""
            <div style="background: linear-gradient(135deg, #f8fafc 0%, #e2e8f0 100%); 
                       padding: 25px; border-radius: 15px; margin: 15px 0; 
                       border: 1px solid #cbd5e1; box-shadow: 0 4px 15px rgba(0,0,0,0.1);">
                <h4 style="color: #1e3a8a; margin-bottom: 20px; font-family: Arial, sans-serif;">Goal Setting</h4>
            </div>
            """, unsafe_allow_html=True)
            
            start_date = st.date_input("Start Date", key="start_date")
            starting_score = st.number_input("Starting Score", min_value=300, max_value=850, value=620, key="starting_score")
            target_score = st.number_input("Target Score", min_value=300, max_value=850, value=750, key="target_score_new")
            duration_months = st.number_input("Duration (months)", min_value=1, max_value=60, value=12, key="duration_months")
    
    with col2:
        # Financial Profile Card
        with st.container():
            st.markdown("""
            <div style="background: linear-gradient(135deg, #f0fdf4 0%, #dcfce7 100%); 
                       padding: 25px; border-radius: 15px; margin: 15px 0; 
                       border: 1px solid #bbf7d0; box-shadow: 0 4px 15px rgba(0,0,0,0.1);">
                <h4 style="color: #16a34a; margin-bottom: 20px; font-family: Arial, sans-serif;">💼 Financial Profile</h4>
            </div>
            """, unsafe_allow_html=True)
            
            current_dti = st.slider("Current DTI (%)", 0, 100, 35, key="current_dti_new")
            monthly_income = st.number_input("Monthly Income ($)", min_value=0, max_value=50000, value=4500, step=100, key="monthly_income_new")
            min_required_income = st.number_input("Minimum Required Income ($)", min_value=0, max_value=20000, value=2000, step=100, key="min_required_income_new")
    
    # Generate auto-timeline when inputs are provided
    if target_score > starting_score and duration_months > 0:
        st.markdown("---")
        
        # Auto-generate monthly timeline
        from datetime import datetime, timedelta
        from dateutil.relativedelta import relativedelta
        import pandas as pd
        
        # Calculate monthly score progression
        score_improvement_per_month = (target_score - starting_score) / duration_months
        
        # Generate timeline data
        timeline_data = []
        current_date = start_date
        
        for month in range(duration_months + 1):
            if month == 0:
                projected_score = starting_score
                status = "Starting Point"
            elif month == duration_months:
                projected_score = target_score
                status = "Target Achievement"
            else:
                projected_score = starting_score + (score_improvement_per_month * month)
                status = "Progress Milestone"
            
            timeline_data.append({
                "Month": month + 1,
                "Date": current_date.strftime("%b %Y"),
                "Projected Score": round(projected_score),
                "Monthly Gain": 0 if month == 0 else round(score_improvement_per_month),
                "Status": status,
                "Editable Score": round(projected_score)
            })
            
            current_date = current_date + relativedelta(months=1)
        
        # Create editable timeline table
        st.markdown("### 📊 Auto-Generated Monthly Timeline")
        
        # Convert to DataFrame for editing
        df = pd.DataFrame(timeline_data)
        
        # Display editable data table
        edited_df = st.data_editor(
            df,
            column_config={
                "Month": st.column_config.NumberColumn("Month", disabled=True),
                "Date": st.column_config.TextColumn("Date", disabled=True),
                "Projected Score": st.column_config.NumberColumn("Projected Score", disabled=True),
                "Monthly Gain": st.column_config.NumberColumn("Monthly Gain", disabled=True),
                "Status": st.column_config.TextColumn("Status", disabled=True),
                "Editable Score": st.column_config.NumberColumn(
                    "Actual Score",
                    help="Edit this column to track your actual progress",
                    min_value=300,
                    max_value=850,
                    step=1
                )
            },
            disabled=["Month", "Date", "Projected Score", "Monthly Gain", "Status"],
            hide_index=True,
            use_container_width=True,
            key="timeline_editor"
        )
        
        # On Track/Off Track Analysis
        st.markdown("---")
        col1, col2 = st.columns([1, 1])
        
        with col1:
            st.markdown("""
            <div style="background: linear-gradient(135deg, #f0f9ff 0%, #e0f2fe 100%); 
                       padding: 25px; border-radius: 15px; margin: 15px 0; 
                       border: 1px solid #0ea5e9; box-shadow: 0 4px 15px rgba(0,0,0,0.1);">
                <h4 style="color: #0369a1; margin-bottom: 20px; font-family: Arial, sans-serif;">Progress Tracking</h4>
            </div>
            """, unsafe_allow_html=True)
            
            # Calculate tracking status
            current_month = min(len(edited_df), duration_months)
            if current_month > 1:
                actual_scores = edited_df["Editable Score"].tolist()[:current_month]
                projected_scores = edited_df["Projected Score"].tolist()[:current_month]
                
                # Check if on track (within 10 points of projected)
                on_track_count = sum(1 for actual, projected in zip(actual_scores, projected_scores) 
                                   if abs(actual - projected) <= 10)
                
                on_track_percentage = (on_track_count / current_month) * 100
                
                if on_track_percentage >= 80:
                    st.success(f"✅ **ON TRACK** ({on_track_percentage:.0f}%)")
                    st.markdown("You're making excellent progress toward your target!")
                elif on_track_percentage >= 60:
                    st.warning(f"⚠️ **PARTIALLY ON TRACK** ({on_track_percentage:.0f}%)")
                    st.markdown("You're making good progress but could improve consistency.")
                else:
                    st.error(f"❌ **OFF TRACK** ({on_track_percentage:.0f}%)")
                    st.markdown("Consider reviewing your credit improvement strategy.")
            else:
                st.info("📈 Start tracking your actual scores to see progress status")
        
        with col2:
            # Financial Health Check
            st.markdown("""
            <div style="background: linear-gradient(135deg, #fdf4ff 0%, #fae8ff 100%); 
                       padding: 25px; border-radius: 15px; margin: 15px 0; 
                       border: 1px solid #d946ef; box-shadow: 0 4px 15px rgba(0,0,0,0.1);">
                <h4 style="color: #a21caf; margin-bottom: 20px; font-family: Arial, sans-serif;">💼 Financial Health</h4>
            </div>
            """, unsafe_allow_html=True)
            
            # DTI Status
            if current_dti <= 30:
                st.success(f"✅ DTI: {current_dti}% (Excellent)")
            elif current_dti <= 40:
                st.warning(f"⚠️ DTI: {current_dti}% (Good)")
            else:
                st.error(f"❌ DTI: {current_dti}% (Needs Improvement)")
            
            # Income Status
            if monthly_income >= min_required_income:
                income_ratio = monthly_income / min_required_income
                st.success(f"✅ Income: ${monthly_income:,} ({income_ratio:.1f}x minimum)")
            else:
                shortfall = min_required_income - monthly_income
                st.error(f"❌ Income Gap: ${shortfall:,} needed")
            
            # Overall Score
            if target_score >= 750:
                st.success("🎯 Target: Excellent Credit (750+)")
            elif target_score >= 700:
                st.info("🎯 Target: Good Credit (700+)")
            else:
                st.warning("🎯 Target: Fair Credit (Below 700)")
                
    else:
        # Show instruction card when no data is entered
        st.markdown("---")
        st.markdown("""
        <div style="background: linear-gradient(135deg, #f8fafc 0%, #e2e8f0 100%); 
                   padding: 25px; border-radius: 15px; margin: 25px 0; 
                   border: 1px solid #cbd5e1; text-align: center;">
            <h4 style="color: #1e3a8a; margin-bottom: 15px;">How to Use the Credit Score Tracker</h4>
            <p style="color: #475569; margin-bottom: 15px;">
                1. Set your credit score goals and timeline above<br>
                2. Add your financial profile information<br>
                3. View the auto-generated monthly timeline<br>
                4. Edit the "Actual Score" column as you progress<br>
                5. Track whether you're on track or off track
            </p>
            <p style="color: #6b7280; font-style: italic;">Enter your starting score and target score to begin!</p>
        </div>
        """, unsafe_allow_html=True)

def manager_dashboard_tab():
    st.header("👔 Manager Dashboard")
    st.markdown("Advanced analytics and portfolio insights")
    
    # Initialize session state
    if 'manager_df' not in st.session_state:
        st.session_state.manager_df = None
    if 'analytics_generated' not in st.session_state:
        st.session_state.analytics_generated = False
    
    col1, col2 = st.columns([1, 3])
    
    with col1:
        st.subheader("Dashboard Controls")
        seed = st.slider("Random Seed", 1, 100, 7, help="Change to generate different datasets", 
                        key="manager_seed")
        sample_size = st.slider("Sample Size", 50, 500, 100, step=10, key="manager_sample_size")
        
        if st.button("Generate Analytics", type="primary"):
            st.session_state.manager_df = simulate_manager_dataset(n=sample_size, seed=seed)
            st.session_state.analytics_generated = True
    
    # Display analytics if they've been generated
    if st.session_state.analytics_generated and st.session_state.manager_df is not None:
        df = st.session_state.manager_df
        
        with col2:
            # Key metrics
            total_apps = len(df)
            approval_rate = (df['decision'] == 'Approved').mean()
            avg_score = df['credit_score'].mean()
            avg_income = df['monthly_income'].mean()
            
            metrics_col1, metrics_col2, metrics_col3, metrics_col4 = st.columns(4)
            with metrics_col1:
                st.metric("Total Applications", total_apps)
            with metrics_col2:
                st.metric("Overall Approval Rate", f"{approval_rate:.1%}")
            with metrics_col3:
                st.metric("Avg Credit Score", f"{avg_score:.0f}")
            with metrics_col4:
                st.metric("Avg Monthly Income", f"${avg_income:,.0f}")
            
            # Interactive Analysis Selection
            st.markdown("### Select Analysis Type")
            analysis_options = [
                "📊 Distribution Analysis",
                "📈 Statistical Analysis", 
                "🎯 Process Flow Analysis",
                "🧾 Credit Analysis",
                "📉 Portfolio Performance Over Time",
                "💡 Credit Score Improvement Analysis"
            ]
            
            selected_analysis = st.selectbox(
                "Choose which analysis to display:",
                analysis_options,
                index=0,
                key="analytics_selection"
            )
            
            # Conditional Analytics Visualizations
            if selected_analysis == "📊 Distribution Analysis":
                dist_col1, dist_col2 = st.columns(2)
                
                with dist_col1:
                    st.markdown("**Credit Score Distribution**")
                    fig_score_hist = create_histogram_chart(
                        df['credit_score'], 
                        "Credit Score Distribution", 
                        "Credit Score", 
                        bin_size=15
                    )
                    st.plotly_chart(fig_score_hist, use_container_width=True)
                
                with dist_col2:
                    st.markdown("**Monthly Income Distribution**")
                    fig_income_hist = create_histogram_chart(
                        df['monthly_income'], 
                        "Monthly Income Distribution", 
                        "Monthly Income (USD)", 
                        bin_size=20
                    )
                    st.plotly_chart(fig_income_hist, use_container_width=True)

            elif selected_analysis == "📈 Statistical Analysis":
                stat_col1, stat_col2 = st.columns(2)
                
                with stat_col1:
                    st.markdown("**Average DTI by Service**")
                    dti_by_service = {
                        service: df[df['service'] == service]['dti'].tolist() 
                        for service in df['service'].unique()
                    }
                    fig_dti_box = create_box_plot(
                        dti_by_service, 
                        "DTI Distribution by Service", 
                        "Debt-to-Income Ratio"
                    )
                    st.plotly_chart(fig_dti_box, use_container_width=True)
                
                with stat_col2:
                    st.markdown("**Median Credit Score by Service**")
                    metrics_by_service = {}
                    for service in df['service'].unique():
                        service_data = df[df['service'] == service]
                        normalized_scores = ((service_data['credit_score'] - 300) / (850 - 300)) * 100
                        metrics_by_service[service] = normalized_scores.tolist()
                    
                    fig_violin = create_violin_plot(
                        metrics_by_service, 
                        "Credit Score Distribution Density", 
                        "Normalized Score (0-100)"
                    )
                    st.plotly_chart(fig_violin, use_container_width=True)

            elif selected_analysis == "🎯 Process Flow Analysis":
                flow_col1, flow_col2 = st.columns(2)
                
                with flow_col1:
                    st.markdown("**Application Processing Funnel**")
                    funnel_stages = ["Total Applications", "Under Review", "Final Review", "Approved"]
                    funnel_values = [
                        len(df),
                        int(len(df) * 0.85),
                        int(len(df) * 0.65),
                        len(df[df['decision'] == 'Approved'])
                    ]
                    
                    fig_funnel = create_funnel_chart(
                        funnel_stages, funnel_values, "Application Processing Funnel"
                    )
                    st.plotly_chart(fig_funnel, use_container_width=True)
                
                with flow_col2:
                    st.markdown("**Financial Metrics Correlation Matrix**")
                    import numpy as np
                    
                    numeric_cols = ['credit_score', 'monthly_income', 'dti']
                    corr_data = []
                    labels = ['Credit Score', 'Monthly Income', 'DTI Ratio']
                    
                    for i, col1 in enumerate(numeric_cols):
                        row_corr = []
                        for j, col2 in enumerate(numeric_cols):
                            if i == j:
                                correlation = 1.0
                            else:
                                correlation = np.corrcoef(df[col1], df[col2])[0, 1]
                            row_corr.append(correlation)
                        corr_data.append(row_corr)
                    
                    fig_heatmap = create_heatmap_chart(
                        corr_data, labels, labels, "Financial Metrics Correlation Matrix"
                    )
                    st.plotly_chart(fig_heatmap, use_container_width=True)

            elif selected_analysis == "🧾 Credit Analysis":
                # Enhanced scatter plot with premium colors
                fig_scatter = create_scatter_plot(df, "Income vs Credit Score Analysis")
                st.plotly_chart(fig_scatter, use_container_width=True)
                
                # DTI analysis
                fig_dti = create_dti_threshold_chart(df)
                st.plotly_chart(fig_dti, use_container_width=True)

            elif selected_analysis == "📉 Portfolio Performance Over Time":
                trend_col1, trend_col2 = st.columns(2)
                
                with trend_col1:
                    st.markdown("**Service Approval Rate Trends Over Time**")
                    months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun']
                    
                    cc_rates = [0.65, 0.68, 0.71, 0.69, 0.73, 0.75]
                    mtg_rates = [0.45, 0.48, 0.52, 0.49, 0.54, 0.57]
                    loan_rates = [0.72, 0.74, 0.76, 0.75, 0.78, 0.80]
                    
                    fig_trends = create_multi_line_chart(
                        months,
                        [cc_rates, mtg_rates, loan_rates],
                        "Service Approval Rate Trends",
                        "Month",
                        "Approval Rate",
                        ["Credit Card", "Mortgage", "Personal Loan"]
                    )
                    st.plotly_chart(fig_trends, use_container_width=True)
                    
                    with trend_col2:
                        st.markdown("**Application Portfolio Performance Analysis**")
                    
                    portfolio_months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun']
                    approved_apps = [45, 52, 61, 58, 67, 73]
                    pending_apps = [12, 15, 18, 14, 19, 22]
                    declined_apps = [23, 21, 19, 25, 18, 16]
                    
                    fig_portfolio = create_area_chart(
                        portfolio_months,
                        [approved_apps, pending_apps, declined_apps],
                        "Application Portfolio Performance",
                        "Month",
                        "Number of Applications",
                        ["Approved", "Pending", "Declined"]
                    )
                    st.plotly_chart(fig_portfolio, use_container_width=True)

            elif selected_analysis == "💡 Credit Score Improvement Analysis":
                st.markdown("**Credit Score Improvement Factor Breakdown**")
                
                waterfall_categories = ['Starting Score', 'Payment History', 'Utilization Reduction', 
                                      'Account Age', 'New Credit', 'Final Score']
                waterfall_values = [650, 25, 30, 15, -5, 0]
                
                fig_waterfall = create_waterfall_chart(
                    waterfall_categories, waterfall_values, 
                    "Credit Score Improvement Factors Analysis"
                )
                st.plotly_chart(fig_waterfall, use_container_width=True)

            # Data table (always show regardless of selection)
            st.subheader("Application Details")
            st.dataframe(
                df.style.format({
                    'monthly_income': '${:,.2f}',
                    'dti': '{:.1%}'
                }),
                use_container_width=True
            )

def requirements_overview_tab():
    st.header("Requirements Overview")
    st.markdown("Comprehensive breakdown of all service requirements")
    
    # Credit Card Requirements
    st.subheader("Credit Card Requirements")
    cc_col1, cc_col2, cc_col3 = st.columns(3)
    with cc_col1:
        st.metric("Minimum Credit Score", CC_REQUIREMENTS["minScore"])
    with cc_col2:
        st.metric("Minimum Monthly Income", f"${CC_REQUIREMENTS['minIncome']:,.0f}")
    with cc_col3:
        st.metric("Maximum DTI", f"{CC_REQUIREMENTS['maxDTI']:.0%}")
    
    st.markdown("**Additional Requirements:**")
    st.write("• Valid email with TLD ≥ 2 characters")
    st.write("• No 60+ day delinquencies in the last 12 months")
    
    # Mortgage Requirements
    st.subheader("Mortgage Requirements")
    mtg_col1, mtg_col2, mtg_col3, mtg_col4, mtg_col5 = st.columns(5)
    with mtg_col1:
        st.metric("Minimum Credit Score", MTG_REQUIREMENTS["minScore"])
    with mtg_col2:
        st.metric("Maximum DTI", f"{MTG_REQUIREMENTS['maxDTI']:.0%}")
    with mtg_col3:
        st.metric("Minimum Down Payment", f"{MTG_REQUIREMENTS['minDownPct']:.0%}")
    with mtg_col4:
        st.metric("Maximum LTV", f"{MTG_REQUIREMENTS['maxLTV']:.0%}")
    with mtg_col5:
        st.metric("Min Employment History", f"{MTG_REQUIREMENTS['minEmploymentMonths']} months")
    
    # Personal Loan Requirements
    st.subheader("Personal Loan Requirements")
    loan_col1, loan_col2, loan_col3, loan_col4 = st.columns(4)
    with loan_col1:
        st.metric("Minimum Credit Score", LOAN_REQUIREMENTS["minScore"])
    with loan_col2:
        st.metric("Minimum Monthly Income", f"${LOAN_REQUIREMENTS['minIncome']:,.0f}")
    with loan_col3:
        st.metric("Maximum DTI", f"{LOAN_REQUIREMENTS['maxDTI']:.0%}")
    with loan_col4:
        st.metric("Max Loan (% of annual income)", f"{LOAN_REQUIREMENTS['maxIncomeRatio']:.0%}")
    
    st.markdown("**Additional Requirements:**")
    st.write(f"• Minimum {LOAN_REQUIREMENTS['minBankruptcyYears']} years since bankruptcy")
    
    # Visual comparison of all requirements
    st.subheader("Requirements Comparison")
    
    # Credit score comparison
    services = ["Credit Card", "Mortgage", "Personal Loan"]
    min_scores = [CC_REQUIREMENTS["minScore"], MTG_REQUIREMENTS["minScore"], LOAN_REQUIREMENTS["minScore"]]
    
    fig_scores = go.Figure(data=[
        go.Bar(
            x=services,
            y=min_scores,
            marker_color=[COLORS["navy"], COLORS["teal"], COLORS["green"]],
            text=min_scores,
            textposition='auto'
        )
    ])
    fig_scores.update_layout(
        title="Minimum Credit Score Requirements by Service",
        yaxis_title="Credit Score",
        template='plotly_white'
    )
    st.plotly_chart(fig_scores, use_container_width=True)
    
    # DTI comparison
    max_dtis = [CC_REQUIREMENTS["maxDTI"], MTG_REQUIREMENTS["maxDTI"], LOAN_REQUIREMENTS["maxDTI"]]
    
    fig_dti = go.Figure(data=[
        go.Bar(
            x=services,
            y=max_dtis,
            marker_color=[COLORS["orange"], COLORS["red"], COLORS["blue_gray"]],
            text=[f"{dti:.0%}" for dti in max_dtis],
            textposition='auto'
        )
    ])
    fig_dti.update_layout(
        title="Maximum DTI Requirements by Service",
        yaxis_title="Maximum DTI",
        yaxis=dict(tickformat='.0%'),
        template='plotly_white'
    )
    st.plotly_chart(fig_dti, use_container_width=True)

if __name__ == "__main__":
    main()
