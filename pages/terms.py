import streamlit as st

# Page Configuration
st.set_page_config(page_title="Terms & Conditions - Nexus Solver", layout="wide")

# Professional Styling
st.markdown("""
    <style>
    .legal-header { font-size: 36px; font-weight: bold; color: #2C3E50; text-align: center; margin-bottom: 10px; }
    .legal-date { font-size: 14px; color: #888; text-align: center; margin-bottom: 30px; }
    .legal-section { font-size: 22px; font-weight: bold; color: #4A90E2; margin-top: 25px; border-bottom: 2px solid #eee; padding-bottom: 5px; }
    .legal-text { font-size: 16px; color: #444; line-height: 1.8; text-align: justify; margin-bottom: 15px; }
    </style>
    """, unsafe_allow_html=True)

st.markdown('<p class="legal-header">Terms and Conditions</p>', unsafe_allow_html=True)
st.markdown('<p class="legal-date">Last Updated: February 26, 2026</p>', unsafe_allow_html=True)

st.write("---")

# 1. Introduction
st.markdown('<p class="legal-section">1. Agreement to Terms</p>', unsafe_allow_html=True)
st.markdown("""
<div class="legal-text">
Welcome to <b>Nexus Solver (nexussolver.in)</b>. By accessing or using our website, tools, and services, you agree to be bound by these Terms and Conditions. This agreement is a legally binding contract between you (the User) and Nexus Solver (managed by Admin/Neo). If you do not agree with any part of these terms, you are prohibited from using the site and must discontinue use immediately.
<br><br>
Humne ye platform students aur tech enthusiasts ki help ke liye banaya hai. Is site ka har ek feature hamari "User Policy" ke antargat aata hai. Nexus Solver ka upyog karne ka matlab hai ki aapne hamari privacy policy aur user guidelines ko poori tarah samajh liya hai.
</div>
""", unsafe_allow_html=True)

# 2. Intellectual Property
st.markdown('<p class="legal-section">2. Intellectual Property Rights</p>', unsafe_allow_html=True)
st.markdown("""
<div class="legal-text">
Nexus Solver aur isse jude projects jaise <b>'Nexus AI'</b> aur <b>'Study Ptnr'</b> ka saara proprietary code, design, graphics, aur interface hamari intellectual property hai. Hamara "Handwriting Generation AI" aur "Llama3 Optimization" algorithms hamare private research ka hissa hain. 
<br><br>
Users ko hamara content copy karne, modify karne, ya reverse-engineer karne ki anumati nahi hai. Aap hamare tools ka istemal sirf personal aur educational purposes ke liye kar sakte hain. Commercial use ke liye aapko Admin se explicit written permission leni hogi.
</div>
""", unsafe_allow_html=True)

# 3. User Representation
st.markdown('<p class="legal-section">3. User Responsibilities & Conduct</p>', unsafe_allow_html=True)
st.markdown("""
<div class="legal-text">
Site ka istemal karte waqt aap vachan dete hain ki:
<ul>
    <li>Aap koi bhi illegal kaam ya spamming nahi karenge.</li>
    <li>Aap hamare server infrastructure ko bypass karne ki koshish nahi karenge.</li>
    <li>Aap AI output ka istemal kisi bhi tarah ki misinformation failane ke liye nahi karenge.</li>
    <li>Aap automated bots ya scrapers ka istemal site ka data nikalne ke liye nahi karenge.</li>
</ul>
Nexus Solver ek learning platform hai. Kisi bhi tarah ka suspicious activity paye jane par Admin ke paas poora adhikaar hai ki wo aapka access bina kisi notice ke block kar dein.
</div>
""", unsafe_allow_html=True)

# 4. Service Description & AI Accuracy
st.markdown('<p class="legal-section">4. Description of Services & AI Accuracy</p>', unsafe_allow_html=True)
st.markdown("""
<div class="legal-text">
Nexus Solver ek AI-driven utility platform hai jo complex problem solving, coding assistance, aur educational tools provide karta hai. Halanki hum koshish karte hain ki AI dwara diye gaye jawab 100% accurate hon, lekin AI models kabhi-kabhi galat ya "hallucinated" jankari de sakte hain.
<br><br>
Isliye, Nexus Solver kisi bhi galat output ke liye zimmedar nahi hoga. Users ko mashwara diya jata hai ki wo critical information ko verify zaroor karein. Hamara multi-camera monitoring aur 'Study Ptnr' handwriting module abhi development phase mein hain aur unki availability Admin ke discretion par nirbhar karti hai.
</div>
""", unsafe_allow_html=True)

# 5. Limitation of Liability
st.markdown('<p class="legal-section">5. Limitation of Liability</p>', unsafe_allow_html=True)
st.markdown("""
<div class="legal-text">
Nexus Solver (Admin/Neo) kisi bhi tarah ke direct, indirect, ya incidental damages ke liye zimmedar nahi hoga jo site ke istemal se ya istemal na kar pane se paida ho. Isme data loss, server downtime, ya AI errors shaamil hain. 
<br><br>
Humne apni site ko Google Cloud ke secure environment mein host kiya hai, lekin internet ki anishchitataon (uncertainties) ke kaaran hum 100% error-free operation ki guarantee nahi de sakte.
</div>
""", unsafe_allow_html=True)

# 6. Third Party Links & Ads
st.markdown('<p class="legal-section">6. Third-Party Links & Advertising</p>', unsafe_allow_html=True)
st.markdown("""
<div class="legal-text">
Hamari site par Google AdSense ya anya third-party links dikhaye ja sakte hain. In links par click karne ke baad aap hamari site se bahar chale jate hain. Hum un external sites ke content ya unki privacy policies ke liye zimmedar nahi hain. Hum apne users ko sujhav dete hain ki wo kisi bhi bahari link par click karne se pehle savdhani bartein.
</div>
""", unsafe_allow_html=True)

# 7. Governing Law
st.markdown('<p class="legal-section">7. Governing Law & Jurisdiction</p>', unsafe_allow_html=True)
st.markdown("""
<div class="legal-text">
Ye terms aur conditions India ke kanoon ke mutabiq shasit (governed) hain. Kisi bhi tarah ka legal vivad (dispute) hone par, uska nishkaran <b>Patna, Bihar (India)</b> ki adalaton ke kshetradhikaar (jurisdiction) mein hoga.
</div>
""", unsafe_allow_html=True)

# 8. Changes to Terms
st.markdown('<p class="legal-section">8. Modifications to Terms</p>', unsafe_allow_html=True)
st.markdown("""
<div class="legal-text">
Admin ke paas ye adhikaar surakshit hai ki wo in Terms & Conditions ko kabhi bhi badal sakein. Badlav hone par hum site par notification ya "Last Updated" date update kar denge. Site ka nirantar (continuous) upyog ye darshata hai ki aapne naye badlavon ko sweekar kar liya hai.
</div>
""", unsafe_allow_html=True)

st.write("---")
st.info("For any questions regarding these terms, contact us at: admin@nexussolver.in")
st.markdown('<p style="text-align:center; color:#999;">Copyright © 2026 Nexus Solver | Admin: Neo</p>', unsafe_allow_html=True)
