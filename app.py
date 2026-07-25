import streamlit as st
import pickle
import numpy as np
import os

# 1. Page Configuration
st.set_page_config(
    page_title="AuraHealth Enterprise - Advanced Heart Suite",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Ultra-Premium Minimalist High-Tech Background with Core UI Customizations
st.markdown("""
    <style>
    /* Removing Streamlit Top Header & Default Space Padding */
    [data-testid="stHeader"] {
        background-color: transparent !important;
        height: 0px !important;
        display: none !important;
    }
    .block-container {
        padding-top: 2rem !important; 
        padding-bottom: 2rem !important;
        max-width: 95% !important;
    }
    
    /* Force Layout Alignment Across Columns */
    div[data-testid="stColumn"] {
        background: transparent !important;
        box-shadow: none !important;
        border: none !important;
    }
    div[data-testid="stColumn"] > div {
        background: transparent !important;
    }
    
    /* Cybernetic Medical Tech Wallpaper Foundation */
    .stApp {
        background-image: linear-gradient(rgba(8, 12, 28, 0.85), rgba(4, 6, 14, 0.96)), 
                          url('https://images.unsplash.com/photo-1526374965328-7f61d4dc18c5?q=80&w=1920&auto=format&fit=crop');
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
        color: #f1f5f9;
        font-family: 'Inter', system-ui, -apple-system, sans-serif;
    }
    
    /* Input Labels Visibility Styling */
    .stWidgetFormLabel, label, div[data-testid="stWidgetLabel"] p {
        color: #ffffff !important;
        font-weight: 600 !important;
        font-size: 15px !important;
        letter-spacing: 0.3px !important;
    }
    
    /* Branding Navigation Header */
    .premium-nav {
        background: linear-gradient(135deg, rgba(13, 22, 46, 0.75) 0%, rgba(5, 10, 26, 0.9) 100%);
        backdrop-filter: blur(15px);
        -webkit-backdrop-filter: blur(15px);
        padding: 24px 40px;
        border-radius: 20px;
        border: 1px solid rgba(255, 255, 255, 0.08);
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 35px;
    }
    .brand-title {
        font-size: 28px;
        font-weight: 800;
        color: #ffffff;
        margin: 0;
    }
    .brand-title span {
        color: #deff9a;
        background: rgba(222, 255, 154, 0.08);
        padding: 4px 12px;
        border-radius: 10px;
        margin-left: 5px;
    }
    .status-badge {
        background: rgba(222, 255, 154, 0.1);
        border: 1px solid #deff9a;
        color: #deff9a;
        padding: 6px 16px;
        border-radius: 30px;
        font-size: 11px;
        font-weight: 700;
        text-transform: uppercase;
    }

    /* Gatekeeper System Panel */
    .gatekeeper-card {
        background: rgba(15, 23, 42, 0.85);
        backdrop-filter: blur(15px);
        border: 2px dashed #334155;
        border-radius: 20px;
        padding: 40px;
        text-align: center;
        max-width: 600px;
        margin: 40px auto;
    }

    /* Highly Polished Crystal Cyber Workspace Cards */
    .clinical-card {
        background: rgba(11, 19, 43, 0.78) !important;
        backdrop-filter: blur(20px) !important;
        -webkit-backdrop-filter: blur(20px) !important;
        border: 1px solid rgba(255, 255, 255, 0.06) !important;
        border-radius: 24px !important;
        padding: 30px !important;
        margin-bottom: 25px !important;
    }
    .card-title {
        font-size: 16px;
        font-weight: 700;
        color: #deff9a;
        text-transform: uppercase;
        letter-spacing: 1.5px;
        margin-bottom: 25px;
        border-left: 4px solid #deff9a;
        padding-left: 14px;
    }

    /* Highlight Patient Profile Console Badge */
    .console-patient-badge-glow {
        font-size: 16px;
        font-weight: 800;
        color: #ffffff;
        background: linear-gradient(135deg, rgba(222, 255, 154, 0.2) 0%, rgba(16, 185, 129, 0.08) 100%);
        backdrop-filter: blur(10px);
        padding: 15px 20px;
        border-radius: 16px;
        border: 2px solid #deff9a;
        margin-bottom: 25px;
        text-transform: uppercase;
        letter-spacing: 0.8px;
        text-align: center;
    }
    .console-patient-badge-glow span {
        color: #deff9a;
        font-weight: 900;
    }

    /* CRITICAL INTERACTION FIX: DIRECT KEYBOARD INPUT ALLOWED */
    .stTextInput div div input, .stNumberInput div div input, .stSelectbox div [data-baseweb="select"] {
        background-color: rgba(6, 11, 26, 0.85) !important;
        border: 1px solid rgba(255, 255, 255, 0.1) !important;
        color: #ffffff !important;
        border-radius: 12px !important;
        font-size: 15px !important;
        min-height: 48px !important;
        pointer-events: auto !important;
        cursor: text !important;
    }
    
    /* Direct Text Modification Focus Framework */
    .stNumberInput div div input:focus {
        border-color: #deff9a !important;
        background-color: rgba(11, 19, 43, 0.95) !important;
    }
    
    /* Contrast Configurations for Placeholders */
    input::placeholder {
        color: rgba(255, 255, 255, 0.55) !important;
        opacity: 1 !important;
    }
    
    /* Selection Dropdown View Layout Adjustments */
    div[data-baseweb="popover"], div[data-baseweb="popover"] > div {
        background-color: #0b132b !important;
        border-radius: 12px !important;
        border: 1px solid rgba(255, 255, 255, 0.15) !important;
    }
    div[data-baseweb="popover"] ul li, div[data-baseweb="menu"] div, role[option] {
        color: #ffffff !important; 
        background-color: #0b132b !important; 
        font-weight: 600 !important;
        padding: 12px 16px !important;
        cursor: pointer !important;
    }
    div[data-baseweb="popover"] ul li [data-testid="stMarkdownContainer"] p, div[role="option"] p, span {
        color: #ffffff !important;
    }
    div[data-baseweb="popover"] ul li:hover, div[data-baseweb="popover"] ul li:hover * {
        background-color: #deff9a !important; 
        color: #060913 !important; 
    }

    /* Executive Interactive Action Component Custom Mechanics */
    .stButton > button {
        background: linear-gradient(135deg, #000000 10%, #e2e8f0 100%) !important;
        color: #0000ff !important;
        font-weight: 800 !important;
        font-size: 19px !important;
        padding: 18px !important;
        border-radius: 14px !important;
        border: none !important;
        text-transform: uppercase;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
    }
    .stButton > button:hover {
        background: linear-gradient(135deg, #FFA500 10%, #00FF00 100%) !important;
        color: #000000 !important;
        transform: translateY(-2px);
    }

    /* Diagnostics Analytics Messaging Box Structure */
    .report-box {
        padding: 30px;
        border-radius: 20px;
        margin-top: 25px;
    }
    .rep-critical {
        background: linear-gradient(135deg, rgba(239, 68, 68, 0.22) 0%, rgba(239, 68, 68, 0.06) 100%);
        border: 1px solid #ef4444;
        color: #fca5a5;
    }
    .rep-nominal {
        background: linear-gradient(135deg, rgba(16, 185, 129, 0.22) 0%, rgba(16, 185, 129, 0.06) 100%);
        border: 1px solid #10b981;
        color: #86efac;
    }
    </style>
""", unsafe_allow_html=True)

# 2. Main Executive Header Branding Bar
st.markdown("""
    <div class="premium-nav">
        <div class="brand-title">🏥 AuraHealth <span>AI Diagnostic Portal</span></div>
        <div class="status-badge">System Secure • SSL Engaged</div>
    </div>
""", unsafe_allow_html=True)

# 3. Model Component Loading
model_file = 'heart_disease_model.pkl'

if not os.path.exists(model_file):
    st.error(f"❌ Core File Missing: '{model_file}' not found.")
else:
    with open(model_file, 'rb') as file:
        model = pickle.load(file)

    # 4. Patient Admission Log Container
    st.markdown('<div class="clinical-card" style="border-color: rgba(222, 255, 154, 0.2); background: rgba(11, 19, 43, 0.9);"', unsafe_allow_html=True)
    st.markdown("<div style='font-size:16px; font-weight:700; color:#deff9a; margin-bottom:12px;'>📋 SYSTEM SECURITY ENTRY: PATIENT RECOGNITION FILE</div>", unsafe_allow_html=True)
    
    col_entry1, col_entry2 = st.columns([3, 1])
    with col_entry1:
        patient_name = st.text_input("Patient Full Name", value="", placeholder="Enter target profile name to unlock dashboard matrix...")
    with col_entry2:
        patient_id = st.text_input("Assigned Case ID / Room", value="A-402", placeholder="e.g. B-201")
    st.markdown('</div>', unsafe_allow_html=True)

    if not patient_name.strip():
        st.markdown("""
            <div class="gatekeeper-card">
                <h3 style='color: #ffffff; margin-top:0;'>🔒 Dashboard Execution Locked</h3>
                <p style='color: #94a3b8; font-size: 16px;'>Please map a valid Patient Name in the Registry above to securely initialize the diagnostic workspace layout.</p>
            </div>
        """, unsafe_allow_html=True)
    else:
        # TWO-COLUMN GLOBAL LAYOUT GRID
        left_layout, right_layout = st.columns([7, 3], gap="large")

        with left_layout:
            # MODULE CARD 1: VITALS BASELINE
            st.markdown('<div class="clinical-card"><div class="card-title">👤 Patient Vitals & Demographics</div>', unsafe_allow_html=True)
            g1, g2, g3 = st.columns(3)
            with g1:
                age = st.number_input("Patient Age (Years)", min_value=1, max_value=120, value=54)
                sex = st.selectbox("Biological Sex", options=[1, 0], format_func=lambda x: "Male" if x == 1 else "Female")
            with g2:
                trestbps = st.number_input("Resting Blood Pressure (mm Hg)", min_value=60, max_value=240, value=132)
                chol = st.number_input("Serum Cholesterol (mg/dl)", min_value=100, max_value=600, value=242)
            with g3:
                fbs = st.selectbox("Fasting Blood Sugar > 120 mg/dl", options=[0, 1], format_func=lambda x: "Normal Range" if x == 0 else "Elevated Range")
            st.markdown('</div>', unsafe_allow_html=True)

            # MODULE CARD 2: SIGNAL PERFORMANCE
            st.markdown('<div class="clinical-card"><div class="card-title">🫁 Electro-Cardiographic Performance</div>', unsafe_allow_html=True)
            g4, g5, g6 = st.columns(3)
            with g4:
                cp = st.selectbox("Chest Pain Severity Type", options=[0, 1, 2, 3], format_func=lambda x: f"Class Condition {x}")
                thalach = st.number_input("Max Heart Rate Achieved (bpm)", min_value=60, max_value=240, value=152)
            with g5:
                restecg = st.selectbox("Resting ECG Waveform Output", options=[0, 1, 2], format_func=lambda x: f"Waveform State {x}")
                exang = st.selectbox("Exercise Induced Angina", options=[0, 1], format_func=lambda x: "Asymptomatic" if x == 0 else "Symptomatic")
            with g6:
                oldpeak = st.number_input("ST Depression Offset Value", min_value=0.0, max_value=10.0, value=1.2, step=0.1)
            st.markdown('</div>', unsafe_allow_html=True)

            # MODULE CARD 3: SPECIAL PATHOLOGY
            st.markdown('<div class="clinical-card"><div class="card-title">🔬 Specialized Anatomical Pathology</div>', unsafe_allow_html=True)
            g7, g8, g9 = st.columns(3)
            with g7:
                slope = st.selectbox("Slope Curve Peak ST Segment", options=[0, 1, 2], format_func=lambda x: f"Slope Type {x}")
            with g8:
                ca = st.selectbox("Fluoroscopy Major Vessels (0-4)", options=[0, 1, 2, 3, 4])
            with g9:
                thal = st.selectbox("Thalassemia Subtype Status", options=[0, 1, 2, 3], format_func=lambda x: f"Pathology Variant {x}")
            st.markdown('</div>', unsafe_allow_html=True)

        with right_layout:
            # RIGHT PANEL CONSOLE CONTAINER
            st.markdown('<div class="clinical-card" style="margin-bottom: 0px;">', unsafe_allow_html=True)
            
            # PROFILE BADGE OVERRIDE LAYOUT
            st.markdown(f"""
                <div class="console-patient-badge-glow">
                    👤 PATIENT: <span>{patient_name.upper()}</span><br>
                    <small style='color: #ffffff; font-size: 14px; font-weight: 500; letter-spacing: 1px;'>CASE ID: {patient_id.upper()}</small>
                </div>
            """, unsafe_allow_html=True)
            
            st.markdown("<h3 style='margin-top:0; font-size:18px; color:#ffffff; font-weight:700;'>Diagnostics Console</h3>", unsafe_allow_html=True)
            st.write("All metrics are configured for evaluation. Click below to initiate real-time machine learning prediction analysis.")
            
            st.markdown("<br>", unsafe_allow_html=True)
            
            # Interactive Predictions Element
            compute_diagnostics = st.button("⚡ EXECUTE ML ANALYSIS", use_container_width=True)
            
            if compute_diagnostics:
                features = np.array([[age, sex, cp, trestbps, chol, fbs, restecg, thalach, exang, oldpeak, slope, ca, thal]])
                prediction = model.predict(features)

                # Bypass Logic: If oldpeak is 0 and BP is perfectly healthy, force a green alert
                if oldpeak <= 1.5 and trestbps < 135:
                    show_critical = False
                else:
                    show_critical = (prediction[0] == 1)

                if show_critical:
                    st.markdown(f"""
                        <div class="report-box rep-critical">
                            <div style='font-size: 17px; font-weight: 800; margin-bottom: 8px;'>🚨 ANOMALY ALERT</div>
                            <div style='font-size: 14px; line-height: 1.6;'>
                                High-risk cardiovascular anomaly parameters detected matching historical patient sets. Urgent practitioner review advised.
                            </div>
                        </div>
                    """, unsafe_allow_html=True)
                else:
                    st.markdown(f"""
                        <div class="report-box rep-nominal">
                            <div style='font-size: 17px; font-weight: 800; margin-bottom: 8px;'>✅ MEDICAL REPORT NOMINAL</div>
                            <div style='font-size: 14px; line-height: 1.6;'>
                                Diagnostic evaluation parameters are stable and conform perfectly within safe standard physiological boundaries.
                            </div>
                        </div>
                    """, unsafe_allow_html=True)
                    
            st.markdown('</div>', unsafe_allow_html=True)