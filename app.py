import streamlit as st
import datetime as dt

st.set_page_config(
    page_title="AI Lifestyle Assistant",
    page_icon="💚",
    layout="wide"
)

# ---------- STYLES ----------
st.markdown("""
    <style>
    .main {
        background-color: #F6FAFF;
        font-family: system-ui, sans-serif;
    }
    .big-font {
        font-size: 26px !important;
        font-weight: 600;
    }
    .score-card {
        padding: 18px;
        border-radius: 16px;
        background-color: #ffffff;
        box-shadow: 0px 4px 12px rgba(0,0,0,0.06);
        text-align: center;
    }
    .avatar-box {
        padding: 20px;
        border-radius: 18px;
        background: linear-gradient(135deg, #4A6CF7, #00C0A3);
        color: white;
        text-align: center;
        font-size: 20px;
        font-weight: 600;
    }
    .section-title {
        font-size: 20px !important;
        font-weight: 600;
        margin-top: 18px;
    }
    </style>
""", unsafe_allow_html=True)


st.title("💚 AI Personal Lifestyle Assistant")
st.write("Non-medical, avatar based lifestyle insights powered by wearable data (Google Fit in full version).")

# ------------ SIDEBAR: GOOGLE FIT MOCK SYNC -------------
st.sidebar.header("📲 Data Source")

sync_mode = st.sidebar.radio(
    "Choose input mode:",
    ["🔗 Sync from Google Fit (demo)", "✍️ Manual entry"]
)

if "steps" not in st.session_state:
    # default values
    st.session_state.steps = 4500
    st.session_state.sleep = 5.5
    st.session_state.water = 5
    st.session_state.heart = 82

if sync_mode.startswith("🔗"):
    st.sidebar.write("In real app: this connects to Google Fit API.")
    if st.sidebar.button("✨ Demo Sync Now"):
        # MOCKED GOOGLE FIT DATA
        st.session_state.steps = 8732
        st.session_state.sleep = 7.4
        st.session_state.water = 7
        st.session_state.heart = 78
        st.sidebar.success("Demo data synced from Google Fit (mock).")
else:
    st.sidebar.write("Enter today’s values (from your smartwatch / Google Fit app).")
    st.session_state.steps = st.sidebar.number_input("🚶 Steps", 0, 30000, value=st.session_state.steps)
    st.session_state.sleep = st.sidebar.number_input("😴 Sleep hours", 0.0, 14.0, value=float(st.session_state.sleep))
    st.session_state.water = st.sidebar.number_input("💧 Water (glasses)", 0, 20, value=st.session_state.water)
    st.session_state.heart = st.sidebar.number_input("❤️ Avg heart rate (bpm)", 0, 180, value=st.session_state.heart)


steps = st.session_state.steps
sleep = st.session_state.sleep
water = st.session_state.water
heart = st.session_state.heart

# ---------- SCORING LOGIC ----------
def calc_productivity(steps, sleep, water):
    score = 0
    # steps
    if steps >= 8000:
        score += 30
    elif steps >= 5000:
        score += 20
    else:
        score += 10
    # sleep
    if 7 <= sleep <= 9:
        score += 30
    elif 5.5 <= sleep < 7 or 9 < sleep <= 10:
        score += 20
    else:
        score += 10
    # water
    if water >= 8:
        score += 25
    elif water >= 5:
        score += 15
    else:
        score += 5

    return min(100, round(score))

def calc_stress(heart, sleep):
    if heart > 90 and sleep < 6:
        return "High (lifestyle tension)"
    elif heart > 75:
        return "Moderate"
    else:
        return "Balanced"

def sleep_rhythm(sleep):
    if 7 <= sleep <= 9:
        return "Consistent"
    elif 6 <= sleep < 7 or 9 < sleep <= 10:
        return "Okay, slightly off"
    else:
        return "Irregular"

def hydration_status(water):
    if water >= 8:
        return "Well hydrated"
    elif water >= 5:
        return "Needs little improvement"
    else:
        return "Low hydration"

def avatar_for_today(steps, sleep, water):
    if sleep < 6:
        return "🦉 Sleep Owl", "Try sleeping 30 minutes earlier tonight for a calmer rhythm."
    elif steps < 5000:
        return "🏃 Step Hero", "A 10-minute walk can refresh your body and mind!"
    elif water < 6:
        return "💧 Aqua Buddy", "Your body would love 2 extra glasses of water today 😊"
    else:
        return "🌞 Wellness Buddy", "You’re in a nice balanced flow today, keep it gentle 💚"


productivity = calc_productivity(steps, sleep, water)
stress_label = calc_stress(heart, sleep)
sleep_label = sleep_rhythm(sleep)
hydration_label = hydration_status(water)
avatar, avatar_msg = avatar_for_today(steps, sleep, water)

# ---------- MAIN DASHBOARD ----------
st.markdown("### 📊 Today’s Lifestyle Summary")

c1, c2, c3, c4 = st.columns(4)
with c1:
    st.markdown(
        f"<div class='score-card'><span class='big-font'>🌟 Productivity</span><br><br><h1>{productivity}/100</h1></div>",
        unsafe_allow_html=True
    )
with c2:
    st.markdown(
        f"<div class='score-card'><span class='big-font'>🌥 Stress Trend</span><br><br><h2>{stress_label}</h2></div>",
        unsafe_allow_html=True
    )
with c3:
    st.markdown(
        f"<div class='score-card'><span class='big-font'>😴 Sleep Rhythm</span><br><br><h2>{sleep_label}</h2></div>",
        unsafe_allow_html=True
    )
with c4:
    st.markdown(
        f"<div class='score-card'><span class='big-font'>💧 Hydration</span><br><br><h2>{hydration_label}</h2></div>",
        unsafe_allow_html=True
    )

st.markdown("<br>", unsafe_allow_html=True)

# ---------- AVATAR COMPANION ----------
st.markdown(f"<div class='avatar-box'>{avatar}<br><br>{avatar_msg}</div>", unsafe_allow_html=True)

# ---------- SUGGESTIONS ----------
st.markdown("<div class='section-title'>🌼 Tiny Habit Suggestions for Today</div>", unsafe_allow_html=True)
if sleep < 6:
    st.write("• Go to bed 30 minutes earlier than usual tonight.")
if steps < 5000:
    st.write("• Add a 10-minute walk (even inside home / hostel corridor).")
if water < 6:
    st.write("• Drink 2 glasses of water in the next 2 hours.")
if heart > 85:
    st.write("• Sit calmly and take 5 slow deep breaths.")

if all([
    sleep >= 6,
    steps >= 5000,
    water >= 6,
    heart <= 85
]):
    st.write("• You’re doing well today. Just maintain this calm rhythm 💚")


st.markdown("---")

# ---------- WRAPPED CARD PREVIEW ----------
st.markdown("<div class='section-title'>🗓 Weekly / Monthly Wellness Card (Concept)</div>", unsafe_allow_html=True)
st.write("Inspired by Spotify Wrapped – our app will generate shareable cards like this:")

colA, colB = st.columns(2)
with colA:
    st.markdown(
        """
        **Weekly Wrapped (Sample)**  
        • Steps: 48,320  
        • Sleep rhythm: 78% consistent  
        • Hydration: 6.5 glasses/day  
        • Stress: Mostly balanced  
        • Avatar of the week: 🦉 Sleep Owl  
        """
    )
with colB:
    st.markdown(
        """
        **Share on:**  
        🟣 Instagram Story  
        🟢 WhatsApp Status  
        🔵 Snapchat / Others  
        
        *In full app: this card will be auto-generated from your Google Fit data and can be shared directly.*
        """
    )

st.markdown("---")
st.caption("Disclaimer: This is a non-medical lifestyle assistant. No disease prediction or diagnosis is performed.")
