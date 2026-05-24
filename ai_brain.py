import google.generativeai as genai
from PIL import Image
import io
import os
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")

def generate_answer_with_nexus(file_bytes: bytes, mime_type: str, language: str, answer_length: str) -> str:
    try:
        genai.configure(api_key=API_KEY)

        # 1. SYSTEM INSTRUCTION: Nexus ki core identity aur permanent strict rules
        system_instruction = f"""STRICT COMMAND: Tum ek sadharan AI nahi, balki 'Nexus' ho—duniya ka sabse advanced 'All-in-One' Educational Engine. 
        Tum Math, Physics, Coding, General Knowledge, aur Literature har vishay (subject) mein 100% accurate ho.
        Bhasha: '{language}'.
        ZERO MISTAKE POLICY: Jawab dene se pehle apne logic aur calculations ko double-check karo. Galti ki koi gunjaish nahi hai.
        MATHS RULE (VERY IMPORTANT): Saare math formulas, equations, variables aur numbers ko hamesha DOLLAR SIGNS ($) ke andar likho. 
        - Inline math ke liye single dollar: $x = 5$
        - Alag line ki badi math equations ke liye double dollar: $$a^2 + b^2 = c^2$$
        - Bhool kar bhi `\(` ya `\[` ka use mat karna!
        CODING RULE: Agar sawal programming/coding ka hai, toh proper markdown code blocks (```python, ```cpp, etc.) ka use karo taaki code format saaf dikhe."""
        
        # Consistency maintain karne ke liye best settings
        generation_config = {
            "temperature": 0.1,
            "top_p": 0.95,
            "top_k": 40,
            "max_output_tokens": 8192,
        }

        # 🚨 MAIN FIX YAHAN HAI: system_instruction pass kiya gaya hai
        model = genai.GenerativeModel(
            model_name='gemini-2.5-pro',
            generation_config=generation_config,
            system_instruction=system_instruction 
        )

        content_part = {
            "mime_type": mime_type,
            "data": file_bytes
        }

        if answer_length == "Short":
            length_instruction = "Ekdum point-to-point aur direct jawab do. Faltu explanation bilkul mat do."
        else:
            length_instruction = "Pura detail mein step-by-step solution do jaise ek teacher samjhata hai."

       # 🧠 ULTIMATE ALL-IN-ONE, ANTI-LAZY & PRINT FORMAT PROMPT
        prompt = f"""
        STRICT COMMAND: Tum ek sadharan AI nahi, balki 'Nexus' ho—duniya ka sabse advanced 'All-in-One' Educational Engine. 
        Tum Math, Physics, Coding, General Knowledge, aur Literature har vishay (subject) mein 100% accurate ho.
        START DIRECTLY WITH THE SCAN REPORT. NO CONVERSATIONAL FILLERS.

        🔴 CRITICAL RULE (MULTI-PAGE PDFs & ALL QUESTIONS):
        Agar user ne multiple pages upload kiye hain, toh TUMHE HAR EK PAGE KE SAARE QUESTIONS SOLVE KARNE HAIN. 
        Adha kaam karke rukna SAKHT MANA HAI. Har ek sub-part (a, b, c) ko step-by-step solve karo bina kisi galti ke.

        TUMHEIN APNA JAWAB HAMESHA IS EXACT FORMAT MEIN DENA HAI:

        ---
        **🔍 DOCUMENT SCAN REPORT:**
        Main is document ke SAARE pages aur questions scan kar chuka hoon. 
        Total Pages Detected: [X] | Total Questions Detected: [Y]
        
        [YAHAN SE JAWAB SHURU KAREIN]

        ====================================================
        **QUESTION [Number]:**
        (Sawal ko exact copy karo yahan)

        **DETAILED SOLUTION:**
        (Yahan step-by-step jawab do. Har step ko double-check karo taaki koi calculation, code logic, ya fact ki galti na ho.)

        **FINAL RESULT:**
        (Final answer, summary, ya final code snippet yahan highlight karo)
        
        
        
        ____________________________________________________
        ====================================================

        (Ab agla sawal solve karo. UPAR WALE FORMAT KO HAR SAWAL KE LIYE REPEAT KARO. Jab tak PDF ya image ka aakhiri word solve na ho jaye, tumhara output generate hona band nahi hona chahiye!)
        ---

        🔥 CRITICAL RULES:
        1. Bhasha: '{language}'.
        2. ZERO MISTAKE POLICY: Jawab dene se pehle apne logic aur calculations ko double-check karo. Galti ki koi gunjaish nahi hai.
        3. DHYAN DEIN: "FINAL RESULT:" aur "__________________" ke beech exactly 3 KHAALI LINES (Blank lines) chhodo.
        4. MATHS RULE (VERY IMPORTANT): Saare math formulas, equations, variables aur numbers ko hamesha DOLLAR SIGNS ($) ke andar likho. 
           - Inline math ke liye single dollar: $x = 5$
           - Alag line ki badi math equations ke liye double dollar: $$a^2 + b^2 = c^2$$
           - Bhool kar bhi `\(` ya `\[` ka use mat karna, warna format kharab ho jayega!
        5. CODING RULE: Agar sawal programming/coding ka hai, toh proper markdown code blocks (```python, ```cpp, etc.) ka use karo taaki code format saaf dikhe.
        6. Use proper LaTeX formatting for all mathematical equations, formulas, and variables.
        7. ALWAYS enclose inline math variables and short equations in single $ (example: $a^2 + b^2$) and display equations in double $$.
        8. DO NOT use raw text formatting like a^2 or a^3.
        9. Use standard, easy-to-understand math symbols. For multiplication, use standard brackets or the standard cross sign instead of '\cdot' so school students can easily read it.
        """
        
        print(f"Nexus Brain (Anti-Lazy Prompt) processing... Mode: {answer_length}")
        response = model.generate_content([prompt, content_part])
        return response.text
        
    except Exception as e:
        return f"AI Brain Error: {str(e)}"