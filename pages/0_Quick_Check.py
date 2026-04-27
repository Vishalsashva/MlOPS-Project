import streamlit as st

st.set_page_config(
    page_title="AquaSense | Quick Check",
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
        font-size: 2.5rem;
        font-weight: 700;
        background: linear-gradient(135deg, #06B6D4 0%, #0891B2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        text-align: center;
        margin-bottom: 10px;
    }
    
    .sub-header {
        font-size: 1rem;
        color: #64748B;
        text-align: center;
        margin-bottom: 30px;
    }
    
    .checklist-item {
        background: #F0F9FF;
        padding: 15px;
        border-radius: 8px;
        margin-bottom: 12px;
        border-left: 4px solid #06B6D4;
    }
    
    .result-safe {
        background: linear-gradient(135deg, #10B981 0%, #059669 100%);
        color: white;
        padding: 25px;
        border-radius: 12px;
        text-align: center;
        box-shadow: 0 10px 15px -3px rgba(16, 185, 129, 0.3);
        margin-top: 20px;
    }
    
    .result-unsafe {
        background: linear-gradient(135deg, #EF4444 0%, #DC2626 100%);
        color: white;
        padding: 25px;
        border-radius: 12px;
        text-align: center;
        box-shadow: 0 10px 15px -3px rgba(239, 68, 68, 0.3);
        margin-top: 20px;
    }
    
    .tip-box {
        background: #FEF3C7;
        padding: 15px;
        border-radius: 8px;
        border-left: 4px solid #F59E0B;
        margin-bottom: 20px;
    }
    
    .stButton>button {
        width: 100%;
        border-radius: 8px;
        background: linear-gradient(135deg, #06B6D4 0%, #0891B2 100%);
        color: white;
        font-weight: 600;
        padding: 0.75rem;
        border: none;
        transition: all 0.3s ease;
        font-size: 1rem;
    }
    
    .stButton>button:hover {
        box-shadow: 0 4px 12px rgba(6, 182, 212, 0.3);
        transform: translateY(-2px);
    }
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="main-header">🚰 Quick Water Check</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-header">Simple water quality check for everyday people - No lab equipment needed!</div>', unsafe_allow_html=True)

st.write("---")

st.markdown("""
<div class="tip-box">
<strong>💡 How It Works:</strong> Answer simple visual and sensory observations about your water. No complicated tests needed!
</div>
""", unsafe_allow_html=True)

st.markdown("### 👀 Observe Your Water")

# Initialize score
safety_score = 0
max_score = 0

col1, col2 = st.columns(2)

with col1:
    st.markdown("**Appearance**")
    clarity = st.radio(
        "Is the water clear?",
        ["✅ Crystal clear", "🔶 Slightly cloudy", "❌ Very cloudy/murky"],
        key="clarity"
    )
    if clarity == "✅ Crystal clear":
        safety_score += 2
    elif clarity == "🔶 Slightly cloudy":
        safety_score += 1
    max_score += 2

with col2:
    st.markdown("**Smell**")
    smell = st.radio(
        "How does it smell?",
        ["✅ No smell / Fresh", "🔶 Slightly unusual", "❌ Strong chemical/bad smell"],
        key="smell"
    )
    if smell == "✅ No smell / Fresh":
        safety_score += 2
    elif smell == "🔶 Slightly unusual":
        safety_score += 1
    max_score += 2

col3, col4 = st.columns(2)

with col3:
    st.markdown("**Taste** (just a small sip if you dare!)")
    taste = st.radio(
        "How does it taste?",
        ["✅ Fresh & clean", "🔶 Slightly salty/metallic", "❌ Bitter/chemical taste"],
        key="taste"
    )
    if taste == "✅ Fresh & clean":
        safety_score += 2
    elif taste == "🔶 Slightly salty/metallic":
        safety_score += 1
    max_score += 2

with col4:
    st.markdown("**Particles**")
    particles = st.radio(
        "See any particles/sediment?",
        ["✅ None", "🔶 Few floating particles", "❌ Lots of particles/sediment"],
        key="particles"
    )
    if particles == "✅ None":
        safety_score += 2
    elif particles == "🔶 Few floating particles":
        safety_score += 1
    max_score += 2

st.write("---")

st.markdown("### 🏠 Usage History")

col5, col6 = st.columns(2)

with col5:
    st.markdown("**Source**")
    source = st.radio(
        "Where does this water come from?",
        ["🚰 Tap water (treated)", "🌊 Well water", "💧 Rainwater", "🏞️ Natural source"],
        key="source"
    )
    if source == "🚰 Tap water (treated)":
        safety_score += 1
    max_score += 1

with col6:
    st.markdown("**Time Standing**")
    time_standing = st.radio(
        "How long has this water been stored?",
        ["✅ Fresh (today)", "🔶 A few days", "❌ More than a week"],
        key="time_standing"
    )
    if time_standing == "✅ Fresh (today)":
        safety_score += 1
    elif time_standing == "🔶 A few days":
        safety_score += 0.5
    max_score += 1

st.write("---")

col_button, _ = st.columns([1, 1])
with col_button:
    check_button = st.button("🔍 Check Water Safety", key="check_water")

if check_button:
    percentage = (safety_score / max_score * 100) if max_score > 0 else 0
    
    st.markdown(f"""
    <div style="text-align: center; margin-top: 20px;">
    <h3>Safety Score: {percentage:.0f}%</h3>
    </div>
    """, unsafe_allow_html=True)
    
    if percentage >= 70:
        st.markdown("""
        <div class="result-safe">
            <h2 style="margin:0; color:white;">✅ Water Appears Safe</h2>
            <p style="margin:10px 0 0 0; color:#ECFDF5; font-size:1.05rem;">Based on your observations, this water looks good for drinking!</p>
            <p style="margin:10px 0 0 0; color:#ECFDF5; font-size:0.95rem;"><strong>Pro tip:</strong> For extra safety, consider boiling or using a filter.</p>
        </div>
        """, unsafe_allow_html=True)
        st.balloons()
    elif percentage >= 40:
        st.markdown("""
        <div class="result-unsafe">
            <h2 style="margin:0; color:white;">⚠️ Water Quality Uncertain</h2>
            <p style="margin:10px 0 0 0; color:#FEF2F2; font-size:1.05rem;">Some signs suggest the water may need treatment.</p>
            <p style="margin:10px 0 0 0; color:#FEF2F2; font-size:0.95rem;"><strong>Recommendation:</strong> Boil or filter before drinking.</p>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <div class="result-unsafe">
            <h2 style="margin:0; color:white;">❌ Water Not Safe</h2>
            <p style="margin:10px 0 0 0; color:#FEF2F2; font-size:1.05rem;">Multiple warning signs detected.</p>
            <p style="margin:10px 0 0 0; color:#FEF2F2; font-size:0.95rem;"><strong>DO NOT DRINK!</strong> Get a proper water test or use treated water.</p>
        </div>
        """, unsafe_allow_html=True)
    
    st.write("---")
    st.markdown("""
    ### 📋 What to Look For:
    
    **Signs of GOOD water:**
    - Clear and transparent
    - No smell or fresh smell only
    - Tastes clean
    - No floating particles
    - From treated source (tap water)
    
    **Warning Signs:**
    - Cloudy or discolored
    - Chemical or foul smell
    - Unusual taste
    - Visible sediment
    - From untreated source
    """)
