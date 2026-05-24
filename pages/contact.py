import streamlit as st

# Page Configuration
st.set_page_config(page_title="Contact Us - Nexus Solver", layout="wide")

# Custom CSS for a professional look
st.markdown("""
    <style>
    .contact-header { font-size: 40px; font-weight: bold; color: #4A90E2; text-align: center; }
    .contact-sub { font-size: 18px; color: #666; text-align: center; margin-bottom: 30px; }
    .info-box { background-color: #f9f9f9; padding: 20px; border-radius: 10px; border-left: 5px solid #4A90E2; }
    .email-text { font-size: 20px; font-weight: bold; color: #333; }
    </style>
    """, unsafe_allow_html=True)

st.markdown('<p class="contact-header">Contact Us</p>', unsafe_allow_html=True)
st.markdown('<p class="contact-sub">Nexus Solver team aapki madad ke liye hamesha taiyar hai. Humein judne ke liye niche diye gaye raste chunein.</p>', unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    st.markdown("### 📧 Support & Inquiries")
    st.write("Agar aapko hamare AI tools, API access, ya kisi technical issue ke baare mein sawal puchna hai, toh aap humein mail kar sakte hain.")
    
    st.markdown('<div class="info-box">', unsafe_allow_html=True)
    st.markdown('**Primary Email:**')
    # ---- YAHAN APNA EMAIL DALAIN ----
    st.markdown('<p class="email-text">admin@nexussolver.in</p>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)
    
    st.write("")
    st.markdown("### 🕒 Response Time")
    st.info("Hum koshish karte hain ki har inquiry ka jawab **24 se 48 ghanton** ke andar de dein. Humne Sunday ko off rakha hai, isliye weekend par thoda delay ho sakta hai.")

with col2:
    st.markdown("### 📍 Location & Availability")
    st.write("Nexus Solver ek cloud-based AI platform hai jise **Patna, Bihar (India)** se operate kiya jata hai. Hamara server 24/7 active rehta hai.")
    
    st.markdown("### 🤝 Collaboration")
    st.write("Agar aap ek developer hain aur hamare 'Nexus' ya 'Study Ptnr' project ke sath judna chahte hain, toh subject line mein 'Collaboration' likhkar mail karein.")
    
    # Optional: Yahan aap apna personal ya professional mail bhi de sakte hain
    st.write("For urgent matters: **your-personal-email@gmail.com**")

st.write("---")

# Section for feedback form (Visual only, as Streamlit needs backend for forms)
st.subheader("Send us a Message")
with st.form("contact_form"):
    name = st.text_input("Divyank Kumar")
    email = st.text_input("universallabs.studio@gmail.com")
    message = st.text_area("Feel Free to contact us on Email")
    submit = st.form_submit_button("Submit")
    
    if submit:
        st.success(f"Dhanyawad {name}! Aapka message receive ho gaya hai. (Note: Ye sirf demo hai, email send karne ke liye backend configure karna hoga).")

st.markdown("---")
st.caption("Nexus Solver | Empowering Students with AI | Built by Admin (Neo)")
