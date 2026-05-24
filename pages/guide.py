import streamlit as st

# Page ka tab title aur icon
st.set_page_config(page_title="How it Works - Nexus AI", page_icon="📖", layout="centered")

# Custom design thoda clean dikhne ke liye
st.markdown("""
    <style>
    .step-title { color: #4A90E2; font-size: 24px; font-weight: bold; margin-top: 30px; margin-bottom: 10px;}
    .step-desc { font-size: 16px; color: #444; margin-bottom: 15px; line-height: 1.6;}
    </style>
""", unsafe_allow_html=True)

st.title("📖 How Nexus AI Works")
st.markdown("Welcome to **Study Ptnr**! Chaliye samajhte hain ki humara advanced **Nexus AI Engine** aapke sabse mushkil sawalon ko seconds mein kaise solve karta hai.")
st.markdown("---")

# --- STEP 1 ---
st.markdown('<div class="step-title">Step 1: Upload Your Question</div>', unsafe_allow_html=True)
st.markdown('<div class="step-desc">Apne phone ya laptop se kisi bhi sawal ki photo (JPG/PNG) ya PDF upload karein. Chahe wo copy mein likhe handwritten notes hon ya kisi printed book ka page, Nexus AI ka <b>Smart Computer Vision</b> sab kuch aasani se scan kar leta hai.</div>', unsafe_allow_html=True)

# 🖼️ Photo lagane ki jagah (Jab aap photo upload karenge toh niche wali line se '#' hata kar photo ka naam daal dijiyega)
st.info("📷 (Aapka Screenshot 1 yahan dikhega)")
# st.image("step1.jpg", caption="Photo ya PDF Upload karein", use_container_width=True)


# --- STEP 2 ---
st.markdown('<div class="step-title">Step 2: Powered by Gemini 2.5 Pro</div>', unsafe_allow_html=True)
st.markdown('<div class="step-desc">Aapke sawal ko samajhne aur solve karne ke liye hum Google ke sabse latest aur powerful AI <b>Gemini 2.5 Pro</b> ka istemaal karte hain. Yeh engine Physics, Math, Chemistry, aur Coding ke complex formula ko samajh kar ek human-teacher ki tarah sochta hai.</div>', unsafe_allow_html=True)

# 🖼️ Photo lagane ki jagah
st.info("📷 (Aapka Screenshot 2 yahan dikhega)")
# st.image("step2.jpg", caption="Nexus AI Processing", use_container_width=True)


# --- STEP 3 ---
st.markdown('<div class="step-title">Step 3: Detailed Solution & Live Chat</div>', unsafe_allow_html=True)
st.markdown('<div class="step-desc">Kuch hi seconds mein aapko ekdum detail mein step-by-step jawab mil jata hai. Agar aapko solution ka koi hissa samajh nahi aaya, toh aap side mein maujood <b>Live Chat</b> mein AI se turant cross-question pooch sakte hain!</div>', unsafe_allow_html=True)

# 🖼️ Photo lagane ki jagah
st.info("📷 (Aapka Screenshot 3 yahan dikhega)")
# st.image("step3.jpg", caption="Detailed Answer & Live Chat", use_container_width=True)


# --- STEP 4 ---
st.markdown('<div class="step-title">Step 4: Download PDF Notes</div>', unsafe_allow_html=True)
st.markdown('<div class="step-desc">Sawal solve hone ke baad, aap <b>"Download PDF Notes"</b> button par click karke apne poore solution ka ek clean, well-formatted, aur printable PDF save kar sakte hain. Isse exams ke waqt revision karna bohot aasan ho jata hai.</div>', unsafe_allow_html=True)

# 🖼️ Photo lagane ki jagah
st.info("📷 (Aapka Screenshot 4 yahan dikhega)")
# st.image("step4.jpg", caption="Instant PDF Generation", use_container_width=True)

st.markdown("---")
st.success("🚀 **Taiyaar hain? Sidebar menu se 'Home' par jaiye aur apna pehla sawal solve karke dekhiye!**")