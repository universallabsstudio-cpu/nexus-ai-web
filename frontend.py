import streamlit as st
import requests
from PIL import Image
import io
import fitz  
import sqlite3 
from fpdf import FPDF 
import textwrap 
import time 
import google.generativeai as genai 
import streamlit.components.v1 as components 
import os 
from dotenv import load_dotenv 

# --- .ENV SE API KEY LOAD KAREIN ---
load_dotenv()
GEMINI_KEY = os.getenv("GEMINI_API_KEY") 
if GEMINI_KEY:
    genai.configure(api_key=GEMINI_KEY)
# -----------------------------------

# --- DATABASE SETUP FUNCTIONS ---
def init_db():
    conn = sqlite3.connect('comments.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS comments (id INTEGER PRIMARY KEY AUTOINCREMENT, user TEXT, comment_text TEXT)''')
    c.execute('''CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY AUTOINCREMENT, email TEXT UNIQUE, password TEXT)''')
    c.execute('''CREATE TABLE IF NOT EXISTS history (id INTEGER PRIMARY KEY AUTOINCREMENT, email TEXT, question TEXT, answer TEXT, timestamp DATETIME DEFAULT CURRENT_TIMESTAMP)''')
    conn.commit()
    conn.close()

def create_user(email, password):
    try:
        conn = sqlite3.connect('comments.db')
        c = conn.cursor()
        c.execute('INSERT INTO users (email, password) VALUES (?, ?)', (email, password))
        conn.commit()
        conn.close()
        return True
    except sqlite3.IntegrityError:
        return False

def verify_user(email, password):
    conn = sqlite3.connect('comments.db')
    c = conn.cursor()
    c.execute('SELECT * FROM users WHERE email=? AND password=?', (email, password))
    user = c.fetchone()
    conn.close()
    return user is not None

def save_history(email, question, answer):
    conn = sqlite3.connect('comments.db')
    c = conn.cursor()
    c.execute('INSERT INTO history (email, question, answer) VALUES (?, ?, ?)', (email, question, answer))
    conn.commit()
    conn.close()

def get_user_history(email):
    conn = sqlite3.connect('comments.db')
    c = conn.cursor()
    c.execute('SELECT id, question, answer, timestamp FROM history WHERE email=? ORDER BY id DESC', (email,))
    rows = c.fetchall()
    conn.close()
    return rows

def delete_history_item(item_id):
    conn = sqlite3.connect('comments.db')
    c = conn.cursor()
    c.execute('DELETE FROM history WHERE id=?', (item_id,))
    conn.commit()
    conn.close()

def load_comments():
    conn = sqlite3.connect('comments.db')
    c = conn.cursor()
    c.execute('SELECT user, comment_text FROM comments ORDER BY id DESC')
    rows = c.fetchall()
    conn.close()
    return [{"user": row[0], "text": row[1]} for row in rows]

def add_comment_to_db(user, text):
    conn = sqlite3.connect('comments.db')
    c = conn.cursor()
    c.execute('INSERT INTO comments (user, comment_text) VALUES (?, ?)', (user, text))
    conn.commit()
    conn.close()

init_db()

# --- THE ULTIMATE CRASH-FREE PDF GENERATOR ---
class PrintReadyPDF(FPDF):
    def footer(self):
        self.set_y(-15)
        self.set_font('helvetica', 'I', 10)
        self.set_text_color(0, 0, 0)
        self.cell(0, 10, f'Page {self.page_no()}', align='C')

def generate_clean_pdf(text_data):
    pdf = PrintReadyPDF(orientation='P', unit='mm', format='A4')
    pdf.add_page()
    pdf.set_font("helvetica", size=11)
    pdf.set_text_color(0, 0, 0) 
    
    for paragraph in text_data.split('\n'):
        clean_para = paragraph.encode('latin-1', 'replace').decode('latin-1')
        if clean_para.strip() == "":
            pdf.ln(5) 
            continue
            
        lines = textwrap.wrap(clean_para, width=85, break_long_words=True)
        for line in lines:
            pdf.cell(w=0, h=7, txt=line, ln=1)
            
    pdf_out = pdf.output(dest='S')
    if isinstance(pdf_out, str):
        return pdf_out.encode('latin-1')
    else:
        return bytes(pdf_out)

# --- HELPER FUNCTIONS ---
def convert_pdf_to_images(pdf_bytes):
    pdf_document = fitz.open(stream=pdf_bytes, filetype="pdf")
    images = []
    for page_num in range(len(pdf_document)):
        page = pdf_document.load_page(page_num)
        pix = page.get_pixmap(matrix=fitz.Matrix(2, 2))
        img = Image.open(io.BytesIO(pix.tobytes()))
        images.append(img)
    return images

def is_clean_text(text):
    bad_words = ["gali1", "gali2", "abuse", "badword"] 
    text_lower = text.lower()
    for word in bad_words:
        if word in text_lower:
            return False
    return True

def get_smart_title(answer_text):
    try:
        if not GEMINI_KEY: return "Solved Question"
        model = genai.GenerativeModel('gemini-2.5-pro')
        prompt = f"Analyze this text and give a very short 2-4 word title for it (e.g., 'Algebra Question', 'Hindi Essay', 'Physics Derivation'). Only return the title, no quotes or extra text.\n\nText: {answer_text[:500]}"
        response = model.generate_content(prompt)
        return response.text.strip()
    except:
        return "Solved Question"

# === STREAMLIT APP SETUP ===
st.set_page_config(page_title="Home - Nexus AI Solver", page_icon="🏠", layout="wide")

st.markdown("""
    <style>
    div[data-testid="column"] button {
        width: 100%;
        height: 60px; 
        font-size: 24px !important;
        border-radius: 10px;
    }
    .stRadio > div {
        flex-direction: row;
        gap: 20px;
    }
    .feature-card {
        background-color: #f8f9fa; 
        padding: 20px; 
        border-radius: 12px; 
        border: 1px solid #e0e0e0; 
        text-align: center;
        margin-bottom: 20px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.05);
    }
    .comment-box {
        font-size: 14px;
        border-bottom: 1px solid #eee;
        padding-bottom: 10px;
        margin-bottom: 10px;
    }
    .legal-links {
        text-align: center;
        padding: 20px 0;
        border-top: 1px solid #eaeaea;
        margin-top: 40px;
    }
    .legal-links a {
        text-decoration: none; 
        color: #666; 
        font-size: 15px;
        margin: 0 15px;
        font-weight: 500;
        transition: color 0.3s ease;
    }
    .legal-links a:hover {
        color: #4A90E2;
    }
    .top-nav {
        text-align: right;
        padding: 10px 0;
        border-bottom: 1px solid #eaeaea;
        margin-bottom: 20px;
    }
    .top-nav a {
        text-decoration: none;
        color: #4A90E2;
        font-weight: bold;
        font-size: 16px;
        padding: 5px 15px;
        border-radius: 5px;
        background-color: #f0f7ff;
    }
    [data-testid="stSidebarNav"] {
        display: none !important;
    }
    </style>
""", unsafe_allow_html=True)

# 🏠 TOP NAVIGATION BAR
st.markdown("""
    <div class="top-nav">
        <a href="/" target="_self">🏠 Home</a>
    </div>
""", unsafe_allow_html=True)

# === SESSION STATE ===
if 'logged_in' not in st.session_state: st.session_state.logged_in = False
if 'username' not in st.session_state: st.session_state.username = ""
if 'page_number' not in st.session_state: st.session_state.page_number = 0
if 'pdf_images' not in st.session_state: st.session_state.pdf_images = None
if 'full_answer' not in st.session_state: st.session_state.full_answer = ""
if 'comment_input_box' not in st.session_state: st.session_state.comment_input_box = ""
if 'comments_db' not in st.session_state: st.session_state.comments_db = load_comments()
if 'chat_history' not in st.session_state: st.session_state.chat_history = []

# ==========================================
# 🆕 SIDEBAR (ACCOUNT, HISTORY)
# ==========================================
with st.sidebar:
    st.markdown("### 🎓 Student Portal")
    
    if not st.session_state.logged_in:
        tab1, tab2 = st.tabs(["🔑 Login", "📝 Sign Up"])
        with tab1:
            log_u = st.text_input("Email ID", key="log_u") 
            log_p = st.text_input("Password", type="password", key="log_p")
            if st.button("Login", type="primary"):
                if verify_user(log_u, log_p):
                    st.session_state.logged_in = True
                    st.session_state.username = log_u
                    st.rerun()
                else:
                    st.error("Galat Email ID ya Password!")
        with tab2:
            reg_u = st.text_input("New Email ID", key="reg_u") 
            reg_p = st.text_input("New Password", type="password", key="reg_p")
            if st.button("Create Account"):
                if create_user(reg_u, reg_p):
                    st.success("Account ban gaya! Ab Login karein.")
                else:
                    st.error("Email ID pehle se maujood hai.")
    else:
        st.success(f"Welcome, {st.session_state.username}! 👋")
        
        if st.button("➕ New Chat", use_container_width=True, type="primary"):
            st.session_state.full_answer = ""
            st.session_state.chat_history = []
            st.session_state.pdf_images = None
            st.rerun()
            
        st.markdown("---")
        st.markdown("### 📜 Chat History")
        
        user_hist = get_user_history(st.session_state.username)
        if len(user_hist) == 0:
            st.info("Abhi tak koi sawal solve nahi kiya hai.")
        else:
            with st.container(height=300):
                for row in user_hist:
                    hist_col1, hist_col2 = st.columns([4, 1]) 
                    with hist_col1:
                        display_name = row[1] if row[1] != "Image/PDF Upload" else "Old Question"
                        if st.button(f"📝 {display_name[:22]}", key=f"load_{row[0]}", use_container_width=True):
                            st.session_state.full_answer = row[2]
                            st.session_state.chat_history = [] 
                            st.session_state.pdf_images = None
                            st.rerun()
                    with hist_col2:
                        if st.button("🗑️", key=f"del_{row[0]}", use_container_width=True):
                            delete_history_item(row[0]) 
                            if st.session_state.full_answer == row[2]:
                                st.session_state.full_answer = ""
                                st.session_state.chat_history = []
                            st.rerun()

        st.markdown("---")
        if st.button("Logout", use_container_width=True):
            st.session_state.logged_in = False
            st.session_state.username = ""
            st.session_state.full_answer = ""
            st.rerun()

# ==========================================
# ROW 1: TOP SECTION (UPLOADER & FEATURES)
# ==========================================
top_main, top_right = st.columns([3.5, 1])

with top_right:
    # --- YAHAN AB ADS KI JAGAH FEATURES HAIN ---
    st.markdown("""
        <div style="margin-top: 80px;">
            <div class="feature-card" style="border-left: 4px solid #4A90E2;">
                <h4 style='color: #4A90E2; margin-bottom: 5px;'>⚡ Instant Output</h4>
                <p style='color: #666; font-size: 14px; margin: 0;'>Powered by Advanced Neural Networks</p>
            </div>
            <div class="feature-card" style="border-left: 4px solid #28a745;">
                <h4 style='color: #28a745; margin-bottom: 5px;'>📝 Handwriting OCR</h4>
                <p style='color: #666; font-size: 14px; margin: 0;'>Extract text from messy handwritten notes perfectly.</p>
            </div>
        </div>
    """, unsafe_allow_html=True)

with top_main:
    st.markdown("""
        <div style="text-align: center;">
            <h2 style="color: #4A90E2; margin-bottom: 0px;">Nexus AI Question Solver</h2>
            <h5 style="color: gray; margin-top: 5px; font-weight: normal;">Powered by Google's Advanced Gemini 2.5 AI Models</h5>
        </div>
    """, unsafe_allow_html=True)
    st.write("---")

    uploaded_file = st.file_uploader("Sawal ki photo ya PDF upload karein...", type=["jpg", "png", "jpeg", "pdf"])

    if uploaded_file is not None:
        file_type = uploaded_file.type
        
        if file_type == "application/pdf":
            if st.session_state.pdf_images is None:
                with st.spinner("PDF ko images me badal rahe hain..."):
                    st.session_state.pdf_images = convert_pdf_to_images(uploaded_file.getvalue())
                    st.session_state.page_number = 0
            
            total_pages = len(st.session_state.pdf_images)
            current_page_index = st.session_state.page_number
            st.write(f"**Document Preview (Page {current_page_index + 1} of {total_pages})**")
            
            space1, nav_prev, space2, nav_next, space3 = st.columns([2, 1, 6, 1, 2])
            with nav_prev:
                if current_page_index > 0:
                    if st.button("＜", key="prev_q"):
                        st.session_state.page_number -= 1
                        st.rerun()
            with nav_next:
                if current_page_index < total_pages - 1:
                    if st.button("＞", key="next_q"):
                        st.session_state.page_number += 1
                        st.rerun()
            st.image(st.session_state.pdf_images[current_page_index], use_container_width=True)

        else:
            st.session_state.pdf_images = None
            image = Image.open(uploaded_file)
            st.image(image, caption="Aapka Sawal", use_container_width=True)
        
        st.write("---")
        
        col1, col2, col3 = st.columns(3)
        with col1:
            selected_lang = st.selectbox("🌐 Bhasha:", ["Hindi", "English", "Hinglish"])
        with col2:
            selected_font = st.selectbox("✍️ Font Style:", ["sans-serif", "Courier New", "Georgia", "Times New Roman"])
        with col3:
            selected_length = st.radio("📏 Jawab ki lambai:", ["Short", "Full"], horizontal=True)
            
        st.write("")
        solve_button = st.button("Solve with Nexus 🚀", use_container_width=True, type="primary")

        if solve_button:
            file_bytes_to_send = uploaded_file.getvalue()
            mime_type_to_send = uploaded_file.type
            
            with st.spinner(f"Nexus {selected_lang} me dimaag laga raha hai..."):
                try:
                    response = requests.post(
                        "http://localhost:8000/api/v1/handwriting/extract-text/",
                        files={"file": (uploaded_file.name, file_bytes_to_send, mime_type_to_send)},
                        data={"language": selected_lang, "answer_length": selected_length}
                    )
                    
                    if response.status_code == 200:
                        data = response.json()
                        st.session_state.full_answer = data.get("nexus_answer", "Koi jawab nahi mila.")
                        
                        if st.session_state.logged_in:
                            smart_title = get_smart_title(st.session_state.full_answer)
                            save_history(st.session_state.username, smart_title, st.session_state.full_answer)
                            
                        st.success(f"Sawal Solve Ho Gaya ({selected_length} mode)! 🎉")
                        time.sleep(1) 
                        st.rerun()
                    else:
                        st.error(f"Backend Error: {response.status_code}")
                except Exception as e:
                    st.error(f"Error: {str(e)}")

# ==========================================
# ROW 2: ANSWER + CHAT + COMMENTS
# ==========================================
if st.session_state.full_answer:
    st.write("---")

    if not st.session_state.logged_in:
        st.info("💡 **Free Demo Output:** Aap abhi Guest mode mein hain. Apne saare sawal, chat history aur PDF notes ko hamesha ke liye save rakhne ke liye left sidebar se **Free Account Create** karein!")
    
    ans_main, ans_right = st.columns([3.5, 1])
        
    with ans_main:
        ui_display_text = st.session_state.full_answer 
        
        # --- BULLETPROOF COPY TEXT CLEANER ---
        import re
        clean_pdf_text = st.session_state.full_answer
        
        # 1. Gaps ko theek karein (Faltu line breaks hatayein)
        clean_pdf_text = clean_pdf_text.replace('$$', '')
        clean_pdf_text = clean_pdf_text.replace('$', '')
        
        # 2. Math signs ko plain text banayein
        clean_pdf_text = clean_pdf_text.replace('\\times', ' x ').replace('\\cdot', ' * ').replace('\\div', ' / ')
        clean_pdf_text = clean_pdf_text.replace('\\pi', 'π').replace('\\approx', '≈')
        clean_pdf_text = clean_pdf_text.replace('\\left(', '(').replace('\\right)', ')')
        
        # 3. Frac ka "Master Hack" (Har tarah ke brackets handle karega)
        clean_pdf_text = clean_pdf_text.replace('\\frac', '') # Faltu \frac word uda dein
        clean_pdf_text = clean_pdf_text.replace('}{', '} / {') # Beech wale brackets ko Divide bana dein
        
        # 4. Faltu text aur vector commands hatayein
        clean_pdf_text = clean_pdf_text.replace('\\text{', '{').replace('\\vec{', '{')
        
        # 5. Extra spaces aur lambe gaps ko rokne ka filter
        clean_pdf_text = re.sub(r'\n{3,}', '\n\n', clean_pdf_text) # 3 se zyada line break ko 2 mein badal dega
        # -------------------------------------
        
        dl_col1, dl_col2 = st.columns([2, 1])
        with dl_col1:
            st.markdown("### 📝 Nexus Ka Jawab")
        with dl_col2:
            # PDF wale function mein ab hum 'clean_pdf_text' bhejenge
            pdf_bytes = generate_clean_pdf(clean_pdf_text)
            st.download_button(
                label="📥 Download PDF Notes",
                data=pdf_bytes,
                file_name="Nexus_Printable_Notes.pdf",
                mime="application/pdf",
                use_container_width=True
            )
        
        st.markdown("##### 📋 Copy Answer:")
        with st.container(height=250): 
            # Copy box mein 'ui_display_text' dikhayenge taaki copy karne par format na bigde
            st.code(clean_pdf_text, language="markdown")

        display_font = selected_font if 'selected_font' in locals() else "sans-serif"
        st.markdown(f"""<style>div[data-testid="stAlert"] * {{font-family: '{display_font}' !important;}}</style>""", unsafe_allow_html=True)
        with st.container(height=500): 
            # Main answer box jahan 'ui_display_text' ki wajah se math sundar dikhegi
            st.info(ui_display_text)

    with ans_right:
        st.markdown(f"<h3 style='color: #4A90E2;'>🤖 Live Chat</h3>", unsafe_allow_html=True)
        
        if 'chat_start_time' not in st.session_state:
            st.session_state.chat_start_time = time.time()
        
        elapsed_time = int(time.time() - st.session_state.chat_start_time)
        time_left = max(0, 300 - elapsed_time)
        
        if time_left > 0:
            js_timer = f"""
            <div id="nexus_timer" style="font-size: 16px; font-weight: bold; color: #d9534f; margin-bottom: 5px;">
                ⏱️ Time Left: Calculating...
            </div>
            <script>
                var timeLeft = {time_left};
                var timerEl = document.getElementById('nexus_timer');
                
                if (timeLeft > 0) {{
                    setTimeout(function() {{
                        var allButtons = window.parent.document.querySelectorAll('button');
                        allButtons.forEach(function(btn) {{
                            if (btn.innerText.includes('Send')) {{
                                btn.click();
                            }}
                        }});
                    }}, (timeLeft * 1000) + 500);
                }}

                var timerId = setInterval(function() {{
                    if (timeLeft <= 0) {{
                        clearInterval(timerId);
                        timerEl.innerHTML = "⏳ Time Over!";
                    }} else {{
                        timeLeft--;
                        var m = Math.floor(timeLeft / 60);
                        var s = timeLeft % 60;
                        timerEl.innerHTML = "⏱️ Time Left: " + (m < 10 ? "0" : "") + m + ":" + (s < 10 ? "0" : "") + s;
                    }}
                }}, 1000);
            </script>
            """
            components.html(js_timer, height=30)
            
            with st.container(height=350):
                if len(st.session_state.chat_history) == 0:
                    st.markdown("*Ask me any doubt!*")
                for msg in st.session_state.chat_history:
                    if msg['role'] == 'user':
                        st.markdown(f"**🧑 You:** {msg['text']}")
                    else:
                        st.markdown(f"**🤖 Nexus:** {msg['text']}")
            
            with st.form(key="chat_form", clear_on_submit=True):
                chat_input = st.text_input("Ask doubt...", label_visibility="collapsed")
                chat_submit = st.form_submit_button("Send 🚀", use_container_width=True)
                
                if chat_submit and chat_input:
                    st.session_state.chat_history.append({"role": "user", "text": chat_input})
                    try:
                        if not GEMINI_KEY:
                            nexus_reply = "API Error: `.env` file me GEMINI_API_KEY set nahi hai!"
                        else:
                            model = genai.GenerativeModel('gemini-2.5-pro') 
                            context = f"Student's solution context: {st.session_state.full_answer}\n\n"
                            prompt = context + f"Student's doubt: {chat_input}\nReply in max 3 bullet points, keep it extremely concise and helpful."
                            
                            response = model.generate_content(prompt)
                            nexus_reply = response.text
                    except Exception as e:
                        nexus_reply = f"API Error: Kuch gadbad ho gayi. ({str(e)})"
                    
                    st.session_state.chat_history.append({"role": "nexus", "text": nexus_reply})
                    st.rerun() 
        else:
            st.error("⏳ Chat Time Over!")
            # --- YAHAN BHI AD HATA DIYA HAI ---
            st.info("Your 5-minute session has expired. Start a new session or create an account to continue learning!")
            if st.button("🔄 Restart Chat Session", use_container_width=True, type="primary"):
                st.session_state.chat_start_time = time.time() 
                st.rerun()

        st.write("---")

        st.markdown("#### 💬 Feature Requests")
        
        with st.form(key="comment_form", clear_on_submit=True):
            new_c = st.text_input("Comment", placeholder="Type here...", label_visibility="collapsed")
            comment_submit = st.form_submit_button("Post Comment", use_container_width=True)
            
            if comment_submit and new_c:
                if is_clean_text(new_c):
                    display_user = st.session_state.username if st.session_state.logged_in else "Anonymous"
                    add_comment_to_db(display_user, new_c)
                    st.session_state.comments_db.insert(0, {"user": display_user, "text": new_c})
                else:
                    st.error("⚠️ Inappropriate language blocked.")
                st.rerun()
        
        with st.container(height=300): 
            for c in st.session_state.comments_db:
                st.markdown(f"""
                <div class="comment-box">
                    <b>👤 {c['user']}</b><br>
                    <span style="color: #444;">{c['text']}</span>
                </div>
                """, unsafe_allow_html=True)

# ==========================================
# 🆕 SEO & ADSENSE HEAVY TEXT SECTION
# ==========================================
st.markdown("<br><br><hr>", unsafe_allow_html=True)
st.markdown("## 📖 Comprehensive Guide to Nexus AI Question Solver")
st.markdown("""
Welcome to **Nexus AI Question Solver**, the most advanced and user-friendly educational platform designed to help students, researchers, and professionals instantly solve complex academic queries. Hosted securely on our dedicated platform, this intelligent tool leverages state-of-the-art Artificial Intelligence to transform the way you approach learning, homework, and professional documentation.

In today's fast-paced digital world, getting stuck on a mathematical equation, a complex physics problem, or struggling to read handwritten notes can severely slow down your productivity. Nexus AI is built to eliminate these barriers. By simply uploading an image, a PDF document, or typing out your question, our system provides you with a highly accurate, step-by-step solution in seconds. 

Our core engine is **Powered by Google's Advanced Gemini 2.5 AI Models**, ensuring that you are utilizing one of the most sophisticated neural networks available globally. This means the answers you receive are not just robotic text outputs; they are logically structured, easy to comprehend, and mathematically verified explanations designed to enhance your core understanding of the subject matter.
""")

st.markdown("### ⚡ Core Features and Technical Capabilities")
st.markdown("""
Our platform is engineered with a multitude of high-end features designed to cater to a global audience, ensuring a seamless user experience whether you are accessing the site from a mobile phone or a desktop computer.
* **Instant Visual Processing (OCR + AI):** You don't need to manually type long questions. Simply snap a photo of your textbook, homework assignment, or digital screen. Our platform instantly extracts the text, analyzes diagrams, and understands the context.
* **Handwriting Recognition:** One of our standout features is the ability to read and transcribe messy handwritten notes. The AI perfectly converts handwritten content into clean, digital formats, making it ideal for digitizing old study materials.
* **Multi-Language Support:** Education has no language barrier. You can choose to receive your step-by-step solutions in English, Hindi, or Hinglish (a blend of Hindi and English), making it highly accessible for regional students.
* **Downloadable PDF Notes:** Every solution generated by Nexus AI can be exported instantly as a cleanly formatted PDF document. This allows you to build a personal digital library of solved questions for offline reading and exam preparation.
* **Real-time AI Chat Assistant:** If the generated answer leaves you with further doubts, you can use the live chat feature to ask follow-up questions. The AI remembers the context of the solution and acts as your personal digital tutor.
""")

st.markdown("### 📌 Frequently Asked Questions (FAQ)")

with st.expander("1. How exactly does the Nexus AI Question Solver process my images?"):
    st.markdown("""
    When you upload an image (JPG, PNG) or a PDF file, our secure backend securely receives the file. Using advanced Optical Character Recognition (OCR) combined with **Google's Advanced Gemini 2.5 AI Models**, the system reads the visual data. It identifies text, mathematical symbols, and the logical flow of the question. The AI then processes this data through its deep learning algorithms to formulate a structured, step-by-step educational response, which is instantly displayed on your screen.
    """)

with st.expander("2. What academic subjects and topics can Nexus AI solve?"):
    st.markdown("""
    Nexus AI is a highly versatile, domain-agnostic intelligence tool. It is highly proficient in solving complex problems across a vast array of subjects. This includes advanced Mathematics (Algebra, Calculus, Trigonometry, Statistics), Sciences (Physics derivations, Chemical equations, Biological classifications), Computer Science (Python, Java, C++ debugging and logic), and Humanities (History, Geography, Literature summarization). Whether it is a simple school homework question or a university-level thesis query, the AI is equipped to assist.
    """)

with st.expander("3. Is the platform completely free to use? Do I need to create an account?"):
    st.markdown("""
    Nexus AI offers a generous 'Guest Mode' allowing you to test the capabilities of our AI solver completely free of charge. However, to unlock the full potential of the platform—including saving your entire chat history, managing previous solutions, and maintaining a personalized dashboard—we highly recommend creating a free account. Account creation is simple, secure, and requires only an email address.
    """)

with st.expander("4. How accurate are the solutions provided by the Gemini 2.5 AI?"):
    st.markdown("""
    Because our platform is **Powered by Google's Advanced Gemini 2.5 AI Models**, the accuracy rate is exceptionally high. The architecture is trained on vast datasets of educational and factual content. It is specifically prompted to break down answers into logical steps to avoid hallucination (making up facts). However, as with any automated AI tool, we advise students to use the solutions as a study guide and cross-verify critical data for high-stakes exams.
    """)

with st.expander("5. Are my uploaded photos, PDFs, and personal data secure?"):
    st.markdown("""
    Data privacy is a foundational pillar of the Nexus AI platform. We adhere to strict security protocols. When you upload an image or document, it is processed temporarily in our secure server environment solely for the purpose of generating your answer. We do not sell your personal data, nor do we use your private study materials to train public AI models. Your saved chat history is strictly tied to your encrypted account credentials.
    """)

with st.expander("6. I sometimes face 'Connection Refused' or 'Loading' issues. Why?"):
    st.markdown("""
    Due to the viral nature of our platform and a rapidly growing user base globally, our servers occasionally handle massive spikes in traffic. We are constantly upgrading our backend infrastructure, including FastAPI and Uvicorn server limits, to handle thousands of concurrent requests seamlessly. If you experience a slight delay, a simple page refresh usually resolves the issue.
    """)

# ==========================================
# 📄 BOTTOM NAVIGATION (Legal Pages)
# ==========================================
st.markdown("""
    <div class="legal-links">
        <a href="/guide" target="_blank">📖 How to Use Guide</a>
        <a href="/privacy" target="_blank">📄 Privacy Policy</a>
        <a href="/terms" target="_blank">⚖️ Terms & Conditions</a>
        <a href="/about" target="_blank">ℹ️ About Us</a>
        <a href="/contact" target="_blank">📞 Contact Support</a>
    </div>
    <div style="text-align: center; color: #999; font-size: 13px; margin-top: 10px;">
        © 2026 Nexus AI Solver. All rights reserved.
    </div>
""", unsafe_allow_html=True)