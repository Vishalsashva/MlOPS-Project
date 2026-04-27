import streamlit as st

st.set_page_config(
    page_title="AquaSense | Water Quality",
    page_icon="💧",
    layout="centered"
)

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }
    
    .main-header {
        font-size: 3rem;
        font-weight: 700;
        color: #0369A1;
        text-align: center;
        margin-bottom: 10px;
        background: linear-gradient(135deg, #0369A1 0%, #0EA5E9 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }
    
    .sub-header {
        font-size: 1.2rem;
        font-weight: 400;
        color: #64748B;
        text-align: center;
        margin-bottom: 40px;
    }
    
    .feature-card {
        background: linear-gradient(135deg, #F0F9FF 0%, #E0F2FE 100%);
        padding: 30px;
        border-radius: 12px;
        border-left: 5px solid #0EA5E9;
        margin-bottom: 20px;
        box-shadow: 0 4px 6px rgba(15, 23, 42, 0.07);
        transition: all 0.3s ease;
    }
    
    .feature-card:hover {
        box-shadow: 0 12px 24px rgba(15, 23, 42, 0.12);
        transform: translateY(-2px);
    }
    
    .feature-title {
        font-size: 1.5rem;
        font-weight: 600;
        color: #0369A1;
        margin-bottom: 10px;
    }
    
    .feature-desc {
        color: #475569;
        font-size: 1rem;
        line-height: 1.6;
        margin-bottom: 15px;
    }
    
    .nav-button {
        background: linear-gradient(135deg, #0EA5E9 0%, #0369A1 100%);
        color: white;
        padding: 12px 24px;
        border-radius: 8px;
        text-decoration: none;
        font-weight: 600;
        display: inline-block;
        transition: all 0.3s ease;
        border: none;
        cursor: pointer;
        width: 100%;
        text-align: center;
    }
    
    .nav-button:hover {
        background: linear-gradient(135deg, #0395D4 0%, #035488 100%);
        box-shadow: 0 6px 12px rgba(6, 182, 212, 0.3);
        transform: translateY(-2px);
    }
    
    .stats-container {
        display: grid;
        grid-template-columns: 1fr 1fr;
        gap: 15px;
        margin: 30px 0;
    }
    
    .stat-box {
        background: white;
        padding: 20px;
        border-radius: 8px;
        text-align: center;
        border: 2px solid #E2E8F0;
    }
    
    .stat-number {
        font-size: 2rem;
        font-weight: 700;
        color: #0EA5E9;
    }
    
    .stat-label {
        color: #64748B;
        font-size: 0.9rem;
        margin-top: 5px;
    }
    
    .features-grid {
        display: grid;
        grid-template-columns: 1fr;
        gap: 20px;
    }
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="main-header">💧 AquaSense AI</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-header">Advanced Machine Learning for Water Quality Analysis</div>', unsafe_allow_html=True)

st.write("---")

st.markdown("""
<div class="stats-container">
    <div class="stat-box">
        <div class="stat-number">3</div>
        <div class="stat-label">Check Methods</div>
    </div>
    <div class="stat-box">
        <div class="stat-number">∞</div>
        <div class="stat-label">For Everyone!</div>
    </div>
</div>
""", unsafe_allow_html=True)

st.write("---")

st.markdown("### 🚀 Available Features")

# Feature 1
st.markdown("""
<div class="feature-card" style="border-left: 5px solid #06B6D4; background: linear-gradient(135deg, #ECFDF5 0%, #D1FAE5 100%);">
    <div class="feature-title" style="color: #059669;">🚰 Quick Water Check (For Everyone!)</div>
    <div class="feature-desc">
    Simple visual observations without any lab equipment. Just observe clarity, smell, taste, and particles to get an instant water safety assessment. Perfect for everyday people!
    </div>
</div>
""", unsafe_allow_html=True)

col1, col2 = st.columns([1, 1])

with col1:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-title">🌊 Water Potability Checker</div>
        <div class="feature-desc">
        For those with lab equipment: Predict water safety by analyzing 9 water quality parameters including pH, hardness, and conductivity.
        </div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-title">⚗️ pH Level Predictor</div>
        <div class="feature-desc">
        Estimate pH levels based on other water quality parameters. Perfect for finding optimal pH without direct measurement.
        </div>
    </div>
    """, unsafe_allow_html=True)

st.write("---")

st.markdown("### 📚 How It Works")

tab1, tab2 = st.tabs(["About", "Parameters"])

with tab1:
    st.markdown("""
    **AquaSense AI** provides multiple ways to check water quality:
    
    1. **Quick Check** - For everyone! Visual observations without equipment
    2. **Predict Water Potability** - Uses machine learning with 9 parameters
    3. **Estimate pH Levels** - Calculates pH from other chemical properties
    
    Whether you have lab equipment or just your senses, we have a solution for you!
    """)

with tab2:
    st.markdown("""
    **Water Quality Parameters Measured:**
    
    | Parameter | Unit | Description |
    |-----------|------|-------------|
    | **pH Level** | - | Acidity/Alkalinity (6.5-8.5 is ideal) |
    | **Hardness** | mg/L | Dissolved minerals concentration |
    | **Total Dissolved Solids** | ppm | All minerals in water |
    | **Chloramines** | ppm | Disinfectant level |
    | **Sulfate** | mg/L | Sulfate ions concentration |
    | **Conductivity** | μS/cm | Electrical conductivity |
    | **Organic Carbon** | ppm | Organic matter content |
    | **Trihalomethanes** | μg/L | Disinfection byproducts |
    | **Turbidity** | NTU | Water clarity measure |
    """)

st.write("---")

st.markdown("""
<div style="background: #ECFDF5; padding: 20px; border-radius: 8px; border-left: 4px solid #10B981; margin-top: 30px;">
<strong>✅ Ready to Start?</strong><br>
Select a feature from the sidebar to begin analyzing water quality!
</div>
""", unsafe_allow_html=True)
