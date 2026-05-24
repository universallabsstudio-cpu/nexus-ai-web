import streamlit as st

# Page Configuration
st.set_page_config(page_title="FAQ - Nexus Solver", layout="wide")

# Custom CSS for styling
st.markdown("""
    <style>
    .main-title { font-size: 45px; font-weight: bold; color: #4A90E2; text-align: center; }
    .faq-question { font-size: 20px; font-weight: bold; color: #2C3E50; margin-top: 20px; }
    .faq-answer { font-size: 16px; color: #555; line-height: 1.6; text-align: justify; }
    </style>
    """, unsafe_allow_html=True)

st.markdown('<p class="main-title">Frequently Asked Questions (FAQ)</p>', unsafe_allow_html=True)
st.write("---")

# Section 1: Introduction to Nexus Solver
with st.expander("1. Nexus Solver kya hai aur iska maksad kya hai?"):
    st.markdown("""
    <div class="faq-answer">
    Nexus Solver ek advanced AI-driven platform hai jo users ko unke sawalon ke turant aur satik (accurate) jawab dene ke liye banaya gaya hai. 
    Is project ka main vision ye hai ki technology ko aam insaan ke liye itna aasan bana diya jaye ki koi bhi apne mushkil se mushkil sawal ka hal 
    AI ki madad se pa sake. Nexus Solver sirf ek website nahi hai, balki ye ek personal assistant ki tarah kaam karta hai jo educational research, 
    coding help, aur general knowledge mein aapki madad karta hai. Hamara focus "Efficiency" aur "Speed" par hai, taaki users ko internet par 
    ghanton search na karna pade.
    </div>
    """, unsafe_allow_html=True)

# Section 2: Technology & Privacy
with st.expander("2. Nexus Solver kis tarah ki technology ka istemal karta hai?"):
    st.markdown("""
    <div class="faq-answer">
    Hamara system optimize kiye gaye AI models (jaise Llama3 optimization) par chalta hai, jo fast response dene mein saksham hain. 
    Humne apne backend ko is tarah se design kiya hai ki ye complex queries ko bhi milliseconds mein process kar sake. Nexus ka core 
    local servers par host kiya gaya hai taaki performance aur control hamare haath mein rahe. Aane wale waqt mein, hum isme 
    multi-camera real-time monitoring aur human-AI interaction features bhi lane wale hain, jisse ye platform aur bhi zinda (interactive) mehsoos hoga.
    </div>
    """, unsafe_allow_html=True)

with st.expander("3. Kya mera data aur queries safe hain?"):
    st.markdown("""
    <div class="faq-answer">
    Haan, bilkul. Privacy hamari sabse badi priority hai. Jab aap Nexus Solver par koi sawal puchte hain, toh wo query hamare server par sirf 
    process hoti hai aur result generate hote hi use discard kar diya jata hai. Hum user ka koi bhi personal data, IP address, ya 
    private identification details store nahi karte. Hamara architecture "Privacy by Design" par adharit hai, jiska matlab hai ki 
    security ko system ke har ek level par apply kiya gaya hai.
    </div>
    """, unsafe_allow_html=True)

# Section 3: Usage & Accessibility
with st.expander("4. Kya Nexus Solver ka istemal karna free hai?"):
    st.markdown("""
    <div class="faq-answer">
    Nexus Solver filhal poori tarah se free hai. Hamara maksad research aur education ko promote karna hai, isliye hum is platform ko 
    un sabhi logon ke liye accessible rakhna chahte hain jo AI ki shakti ka anubhav karna chahte hain. Is tool ko chalane ke liye 
    koi hidden charges ya subscription fees nahi hai. Future mein, agar hum kuch premium features add karte bhi hain, toh core features 
    hamesha free hi rahenge taaki education mein koi rukaawat na aaye.
    </div>
    """, unsafe_allow_html=True)

with st.expander("5. 'Study Ptnr' app aur Nexus mein kya rishta hai?"):
    st.markdown("""
    <div class="faq-answer">
    'Study Ptnr' hamara ek up-coming mobile application project hai jo Kivy framework ka istemal karke banaya ja raha hai. 
    Ye app Nexus Solver ka hi ek extension hoga jo khaas taur par students ke liye design kiya gaya hai. Is app mein ek kamaal ka feature hoga— 
    'Handwriting Generation'. Matlab, jab aap kisi book ya page ki photo click karenge, toh AI uska jawab user ki apni handwriting mein dega. 
    Ye students ke liye assignment aur homework mein ek krantikari badlav layega.
    </div>
    """, unsafe_allow_html=True)

# Section 4: Advanced Features & Roadmap
with st.expander("6. Nexus AI Security Camera se kaise connect hota hai?"):
    st.markdown("""
    <div class="faq-answer">
    Hamare future updates mein hum real-time security monitoring ka feature la rahe hain. Nexus AI aapke home NVR (Network Video Recorder) 
    se connect hokar multi-camera feeds ko analyze karega. Ye sirf video dikhayega nahi, balki ye 'monitor' karega. Agar koi insaan 
    bahut der tak ruka hai, toh AI use pehchanega aur zarurat padne par automated sawal bhi puch sakta hai. Isse home security ek next level 
    par pahunch jayegi jahan technology khud se soch sakegi.
    </div>
    """, unsafe_allow_html=True)

with st.expander("7. Kya ye tool coding mein madad kar sakta hai?"):
    st.markdown("""
    <div class="faq-answer">
    Ji haan, Nexus Solver coding aur software development mein mahir hai. Chahe aap Python, Streamlit, HTML, ya Kivy par kaam kar rahe hon, 
    ye tool aapko bugs fix karne aur naye features develop karne mein help kar sakta hai. Nexus ko developer-friendly banaya gaya hai 
    taaki technical projects ko jaldi se jaldi live kiya ja sake.
    </div>
    """, unsafe_allow_html=True)

# Section 5: Troubleshooting & Contact
with st.expander("8. Agar site kaam na kare toh kya karein?"):
    st.markdown("""
    <div class="faq-answer">
    Nexus Solver ek dynamic platform hai jo kai bar maintenance mode mein ho sakta hai. Agar site slow chal rahi ho ya koi error aaye, 
    toh aap apna browser cache clear kar sakte hain (ipconfig /flushdns) ya page ko refresh kar sakte hain. Hum hamesha apne 
    infrastructure ko update karte rehte hain taaki 99.9% uptime mil sake.
    </div>
    """, unsafe_allow_html=True)

with st.expander("9. Admin (Neo) se contact kaise karein?"):
    st.markdown("""
    <div class="faq-answer">
    Hum apne users ki feedback ko bohot seriously lete hain. Agar aapka koi sujhav (suggestion) hai ya aap koi bug report karna chahte hain, 
    toh hamare 'Contact Us' page par di gayi details ke zariye humse jud sakte hain. Nexus ko behtar banane mein aapka yogdaan 
    hamare liye bohot keemti hai.
    </div>
    """, unsafe_allow_html=True)

st.write("---")
st.info("Nexus Solver - Future of AI Interaction. All rights reserved © 2026.")
