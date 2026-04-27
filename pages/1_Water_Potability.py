import streamlit as st
import pandas as pd
import numpy as np
from src.pipeline.predict_pipeline import CustomData, PredictPipeline
import time

st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: 700;
        color: #1E3A8A;
        text-align: center;
        margin-bottom: 10px;
    }
    
    .sub-header {
        font-size: 1.1rem;
        font-weight: 400;
        color: #64748B;
        text-align: center;
        margin-bottom: 30px;
    }

    .stButton>button {
        width: 100%;
        border-radius: 8px;
        background-color: #3B82F6;
        color: white;
        font-weight: 600;
        padding: 0.75rem;
        border: none;
        transition: all 0.3s ease;
        font-size: 1rem;
    }
    
    .stButton>button:hover {
        background-color: #2563EB;
        box-shadow: 0 4px 6px rgba(37, 99, 235, 0.2);
        transform: translateY(-2px);
    }

    .result-card-safe {
        background: linear-gradient(135deg, #10B981 0%, #059669 100%);
        color: white;
        padding: 25px;
        border-radius: 12px;
        text-align: center;
        box-shadow: 0 10px 15px -3px rgba(16, 185, 129, 0.3);
        animation: fadeIn 0.5s;
    }
    
    .result-card-unsafe {
        background: linear-gradient(135deg, #EF4444 0%, #DC2626 100%);
        color: white;
        padding: 25px;
        border-radius: 12px;
        text-align: center;
        box-shadow: 0 10px 15px -3px rgba(239, 68, 68, 0.3);
        animation: fadeIn 0.5s;
    }
    
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(10px); }
        to { opacity: 1; transform: translateY(0); }
    }
    
    .input-section {
        background: #F8FAFC;
        padding: 20px;
        border-radius: 8px;
        border-left: 4px solid #3B82F6;
    }
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="main-header">🌊 Water Potability Prediction</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-header">Check if your water is safe for consumption</div>', unsafe_allow_html=True)

st.write("---")

st.markdown("### 📋 Enter Water Quality Parameters")

col1, col2 = st.columns(2)

with col1:
    st.markdown('<div class="input-section">', unsafe_allow_html=True)
    ph = st.number_input("pH Level", min_value=0.0, max_value=14.0, value=7.0, step=0.1, help="Normal range is 6.5 to 8.5")
    hardness = st.number_input("Hardness (mg/L)", min_value=0.0, value=196.0, step=1.0, help="Water hardness in mg/L")
    solids = st.number_input("Total Dissolved Solids (ppm)", min_value=0.0, value=22000.0, step=100.0, help="TDS concentration")
    chloramines = st.number_input("Chloramines (ppm)", min_value=0.0, value=7.1, step=0.1, help="Chloramine levels")
    sulphate = st.number_input("Sulfate (mg/L)", min_value=0.0, value=333.0, step=1.0, help="Sulfate concentration")
    st.markdown('</div>', unsafe_allow_html=True)

with col2:
    st.markdown('<div class="input-section">', unsafe_allow_html=True)
    conductivity = st.number_input("Conductivity (μS/cm)", min_value=0.0, value=426.0, step=1.0, help="Electrical conductivity")
    organic_carbon = st.number_input("Organic Carbon (ppm)", min_value=0.0, value=14.2, step=0.1, help="Organic carbon content")
    trihalomethanes = st.number_input("Trihalomethanes (μg/L)", min_value=0.0, value=66.3, step=0.1, help="Disinfection byproducts")
    turbidity = st.number_input("Turbidity (NTU)", min_value=0.0, value=3.9, step=0.1, help="Water clarity measure")
    st.markdown('</div>', unsafe_allow_html=True)

st.write("---")

predict_button = st.button("🔍 Predict Water Quality", key="potability_predict")

if predict_button:
    with st.spinner('🔬 Analyzing chemical profile...'):
        time.sleep(0.5)
        
        try:
            data = CustomData(
                ph=ph,
                Hardness=hardness,
                Solids=solids,
                Chloramines=chloramines,
                Sulfate=sulphate,
                Conductivity=conductivity,
                Organic_carbon=organic_carbon,
                Trihalomethanes=trihalomethanes,
                Turbidity=turbidity
            )
            
            pred_df = data.get_data_as_data_frame()
            predict_pipeline = PredictPipeline()
            
            results = predict_pipeline.predict(pred_df)
            
            if results[0] == 1:
                st.markdown("""
                <div class="result-card-safe">
                    <h2 style="margin:0; color:white;">✅ Water is Potable</h2>
                    <p style="margin:10px 0 0 0; color:#ECFDF5; font-size:1.05rem;">Safe for human consumption</p>
                </div>
                """, unsafe_allow_html=True)
                st.balloons()
            else:
                st.markdown("""
                <div class="result-card-unsafe">
                    <h2 style="margin:0; color:white;">⚠️ Water is NOT Potable</h2>
                    <p style="margin:10px 0 0 0; color:#FEF2F2; font-size:1.05rem;">Contaminant levels exceed safe limits</p>
                </div>
                """, unsafe_allow_html=True)
                
        except Exception as e:
            st.error(f"❌ Error: {e}")
