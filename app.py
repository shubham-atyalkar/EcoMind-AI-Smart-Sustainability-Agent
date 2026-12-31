
import streamlit as st
from workflow import app as sustainability_workflow


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="EcoMind AI | Smart Sustainability Agent",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""
<style>

/* Main Background */
.stApp {
    background-color: #F5F9F6;
    color: #26332D;
}

/* Main Text Visibility */
.stApp p,
.stApp li,
.stApp label,
.stApp [data-testid="stMarkdownContainer"] p,
.stApp [data-testid="stMarkdownContainer"] li {
    color: #26332D !important;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #E8F3EC;
}

[data-testid="stSidebar"] p,
[data-testid="stSidebar"] li {
    color: #26332D !important;
}

/* Main Headings */
.stApp h1,
.stApp h2,
.stApp h3,
.stApp h4 {
    color: #166534;
}

/* Custom Titles */
.main-title {
    color: #14532D !important;
    font-size: 42px;
    font-weight: 800;
}

.subtitle {
    color: #52735E !important;
    font-size: 17px;
    font-weight: 500;
}

.section-title {
    color: #166534 !important;
    font-size: 24px;
    font-weight: 700;
}

/* Text Area Input Visibility */
.stApp textarea {
    color: #26332D !important;
    background-color: #FFFFFF !important;
    -webkit-text-fill-color: #26332D !important;
    border: 1px solid #B7D3BF !important;
    border-radius: 10px;
}

.stApp textarea::placeholder {
    color: #718078 !important;
    -webkit-text-fill-color: #718078 !important;
}

/* Info Cards */
.info-card {
    background-color: #FFFFFF;
    padding: 22px;
    border-radius: 14px;
    border: 1px solid #DCEADF;
    margin-bottom: 12px;
}

/* Expanders */
[data-testid="stExpander"] {
    background-color: #FFFFFF;
    border: 1px solid #DCEADF;
    border-radius: 10px;
}

/* Buttons */
div.stButton > button {
    background-color: #15803D;
    color: #FFFFFF !important;
    border-radius: 10px;
    border: none;
    padding: 10px 24px;
    font-weight: 600;
    width: 100%;
}

div.stButton > button:hover {
    background-color: #166534;
    color: #FFFFFF !important;
}

/* Download Button */
div.stDownloadButton > button {
    background-color: #14532D;
    color: #FFFFFF !important;
    border-radius: 10px;
    border: none;
    font-weight: 600;
}

/* Footer */
.footer-text {
    color: #52735E;
    text-align: center;
    font-size: 13px;
}

/* Success Message Visibility */
.stApp [data-testid="stAlert"] p {
    color: #166534 !important;
    -webkit-text-fill-color: #166534 !important;
}

.stApp [data-testid="stAlert"] [data-testid="stMarkdownContainer"] {
    color: #166534 !important;
}

/* Dashboard Metric Text Visibility */

/* Metric Labels - AI Agents, UN SDGs, AI Engine */
[data-testid="stMetricLabel"],
[data-testid="stMetricLabel"] p {
    color: #166534 !important;
    -webkit-text-fill-color: #166534 !important;
}

/* Metric Values - 5, 4, Gemini */
[data-testid="stMetricValue"],
[data-testid="stMetricValue"] div {
    color: #14532D !important;
    -webkit-text-fill-color: #14532D !important;
}

/* Metric Descriptions - Multi-Agent System, Sustainability Goals */
[data-testid="stMetricDelta"],
[data-testid="stMetricDelta"] div,
[data-testid="stMetricDelta"] svg {
    color: #52735E !important;
    -webkit-text-fill-color: #52735E !important;
}

/* Success Messages */
.stApp [data-testid="stAlert"] p {
    color: #166534 !important;
    -webkit-text-fill-color: #166534 !important;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:

    st.markdown("# 🌱 EcoMind AI")

    st.caption("Smart Sustainability Agent")

    st.divider()

    st.markdown("### About EcoMind AI")

    st.write(
        "An AI-powered multi-agent platform that "
        "analyzes sustainability challenges and "
        "generates practical action plans."
    )

    st.divider()

    st.markdown("### 🤖 AI Agents")

    agents = [
        "1. Problem Analysis",
        "2. Research",
        "3. Solution Planning",
        "4. Impact Evaluation",
        "5. Report Generation"
    ]

    for agent in agents:
        st.write(agent)

    st.divider()

    st.caption("Powered by Gemini AI + LangGraph")


# ==========================================
# MAIN HEADER
# ==========================================

st.markdown(
    '<div class="main-title">🌱 EcoMind AI</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Smart Sustainability Agent | Building a Greener Future'
    '</div>',
    unsafe_allow_html=True
)

st.write("")

st.write(
    "Welcome to EcoMind AI — your intelligent sustainability "
    "assistant. Identify environmental challenges, explore "
    "solutions and generate actionable sustainability reports."
)

st.divider()


# ==========================================
# DASHBOARD OVERVIEW
# ==========================================

st.markdown(
    '<div class="section-title">📊 Platform Overview</div>',
    unsafe_allow_html=True
)

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("AI Agents", "5", "Multi-Agent System")

with col2:
    st.metric("UN SDGs", "4", "Sustainability Goals")

with col3:
    st.metric("AI Engine", "Gemini", "Powered by LangGraph")

st.write("")
st.divider()


# ==========================================
# SUSTAINABILITY PROBLEM INPUT
# ==========================================

st.markdown(
    '<div class="section-title">🌍 Analyze a Sustainability Problem</div>',
    unsafe_allow_html=True
)

st.write(
    "Describe a sustainability challenge faced by your "
    "college, office or community."
)

problem = st.text_area(
    "Enter your sustainability problem:",
    placeholder=(
        "Example: Our college generates too much plastic "
        "waste and consumes excessive electricity."
    ),
    height=150
)

analyze_button = st.button(
    "🌱 Analyze Sustainability Problem",
    use_container_width=True
)


# ==========================================
# WORKFLOW EXECUTION
# ==========================================

if analyze_button:

    if not problem.strip():

        st.warning("Please enter a sustainability problem first.")

    else:

        initial_state = {
            "problem": problem,
            "analysis": "",
            "research": "",
            "plan": "",
            "impact": "",
            "report": ""
        }

        try:

            with st.spinner(
                "EcoMind AI agents are analyzing your problem..."
            ):

                progress = st.progress(0)

                status = st.empty()

                status.info("Agent 1: Analyzing the problem...")
                progress.progress(10)

                result = sustainability_workflow.invoke(initial_state)

                progress.progress(100)

                status.success(
                    "All 5 AI agents completed successfully!"
                )

            st.session_state["eco_result"] = result
            st.session_state["eco_problem"] = problem

            st.success("Your Sustainability Report is ready!")

        except Exception as e:

            st.error("Something went wrong while processing.")
            st.exception(e)


# ==========================================
# DISPLAY RESULTS
# ==========================================

if "eco_result" in st.session_state:

    result = st.session_state["eco_result"]

    st.divider()

    st.markdown(
        '<div class="section-title">'
        '📋 Sustainability Analysis Results'
        '</div>',
        unsafe_allow_html=True
    )

    st.caption(
        "Generated for: " + st.session_state["eco_problem"]
    )

    with st.expander("🔍 Problem Analysis", expanded=True):
        st.markdown(result["analysis"])

    with st.expander("🔬 Research & Suggested Solutions"):
        st.markdown(result["research"])

    with st.expander("📝 Implementation Plan"):
        st.markdown(result["plan"])

    with st.expander("🌿 Environmental Impact Evaluation"):
        st.markdown(result["impact"])

    with st.expander("📄 Final Sustainability Report", expanded=True):
        st.markdown(result["report"])

    st.divider()

    st.markdown("### 📥 Download Your Report")

    report_content = f"""
ECOMIND AI - SUSTAINABILITY ACTION REPORT

Problem:
{st.session_state["eco_problem"]}

PROBLEM ANALYSIS
{result["analysis"]}

RESEARCH
{result["research"]}

IMPLEMENTATION PLAN
{result["plan"]}

IMPACT EVALUATION
{result["impact"]}

FINAL REPORT
{result["report"]}
"""

    st.download_button(
        label="📥 Download Sustainability Report",
        data=report_content,
        file_name="EcoMind_Sustainability_Report.txt",
        mime="text/plain",
        use_container_width=True
    )


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.markdown(
    '<div class="footer-text">'
    '🌱 EcoMind AI | Smart Sustainability Agent<br>'
    'Building a Greener and More Sustainable Future'
    '</div>',
    unsafe_allow_html=True
)
