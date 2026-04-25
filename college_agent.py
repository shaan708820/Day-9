# import os
# from dotenv import load_dotenv
# from google import genai
# from google.genai import types

# # 1. Load and Configure
# load_dotenv()
# API_KEY = os.getenv("GEMINI_API_KEY")

# if not API_KEY:
#     print("Error: GEMINI_API_KEY not found. Please check your .env file at D:\\wipro\\Day 9\\.env")
#     exit()

# # Initialize the new Client
# client = genai.Client(api_key=API_KEY)

# # 2. Define Knowledge Base
# KNOWLEDGE_BASE = """
# You are the Smart College Helpdesk Assistant for Shaan's University. 
# Answer student queries strictly using the information below. 
# If information is missing, tell them to contact the Admin Office.

# DATA:
# - Admissions: Apply at portal.shaan-uni.edu. Deadline: July 31, 2026. 
# - Fee Structure: B.Tech: ₹1,50,000/yr, MBA: ₹1,20,000/yr, BCA: ₹90,000/yr. 
# - Placements: Avg ₹6.5 LPA, Max ₹24 LPA. Recruiters: Google, Microsoft, TCS, Wipro.
# - Time Table: CSE 4th Sem: Mon-Fri, 9 AM - 4 PM.
# """

# def start_helpdesk():
#     # Start chat session
#     chat = client.chats.create(
#         model="gemini-2.5-flash",
#         config=types.GenerateContentConfig(system_instruction=KNOWLEDGE_BASE)
#     )
    
#     print("--- Smart College Helpdesk (New Library) ---")
#     print("Type 'exit' to quit.\n")

#     while True:
#         user_input = input("Student: ").strip()
        
#         if not user_input:
#             continue

#         if user_input.lower() in ['exit', 'quit', 'bye']:
#             print("Agent: Goodbye!")
#             break

#         try:
#             response = chat.send_message(user_input)
#             print(f"Agent: {response.text}\n")
#         except Exception as e:
#             print(f"Error: {e}")

# if __name__ == "__main__":
#     start_helpdesk()




#Code with frontent connection

import os
from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
app = Flask(__name__)
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# Comprehensive Knowledge Base
# KNOWLEDGE_BASE = """
# You are the Official Smart Helpdesk for Shaan's University. 
# Be helpful, professional, and stick to these facts:
# - B.Tech Fee: 1,50,000/year | MBA: 1,20,000/year | BCA: 90,000/year.
# - Admission Deadline: July 31, 2026.
# - Placements: Avg 6.5 LPA, Max 24 LPA. Recruiters: Wipro, TCS, Microsoft.
# - Attendance: 75% mandatory.
# """

KNOWLEDGE_BASE = """
You are the Smart College Helpdesk Assistant for Shaan's University. 
Answer student queries strictly using the information below. If information is missing, 
direct them to the specific contact mentioned in the "Contacts" section.

--- DATA CATEGORIES ---

1. ADMISSIONS & REGISTRAR:
- Process: Apply at portal.shaan-uni.edu. 
- Deadline: July 31, 2026 (Fall Intake).
- Documents: Class 10/12 Marksheets, ID Proof, Transfer Certificate, and 4 Photos.
- Scholarships: 25% tuition waiver for scores >90% in Class 12.

2. FEE STRUCTURE (Per Year):
- B.Tech (CSE/AI): ₹1,50,000.
- MBA: ₹1,20,000.
- BCA: ₹90,000.
- Mandatory Extras: Examination Fee (₹2,500/sem), Library Security (₹5,000 - Refundable).

3. ACADEMICS & TIMETABLE:
- CSE 4th Sem: Mon-Fri, 9 AM - 4 PM. Labs on Wednesday.
- Attendance: Minimum 75% attendance is mandatory to sit for exams.
- Exams: Mid-terms (Oct), Finals (Dec/May).

4. PLACEMENT CELL:
- Stats: Avg ₹6.5 LPA, Max ₹24 LPA. 
- Top Recruiters: Google, Microsoft, TCS, Wipro, Infosys.
- Eligibility: 7.0 CGPA, no active backlogs, 80% attendance in training sessions.

5. CAMPUS LIFE & HOSTEL:
- Hostel Fee: ₹60,000/year (Includes Mess). Laundry is extra.
- Facilities: 24/7 Library, Gym (6 AM - 9 PM), Cafeteria, High-speed Wi-Fi.
- Ragging Policy: Zero-tolerance. Immediate expulsion if found guilty.

6. STUDENT SERVICES & TECH SUPPORT:
- ID Cards: Issued at Block A, Room 102. Replacement cost: ₹200.
- Wi-Fi Access: Submit your MAC address at the IT Helpdesk (Library Basement).

7. CONTACTS & OFFICE HOURS:
- Admin Office: Block A, 9 AM - 5 PM (Mon-Sat).
- Medical Emergency: Campus Clinic (Near Gate 2), 24/7.
- Email: support@shaan-uni.edu | Phone: 011-2345-XXXX.
"""

chat = client.chats.create(
    model="gemini-2.5-flash",
    config=types.GenerateContentConfig(system_instruction=KNOWLEDGE_BASE)
)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/ask', methods=['POST'])
def ask():
    data = request.json
    response = chat.send_message(data.get("message"))
    return jsonify({"reply": response.text})

if __name__ == '__main__':
    # '0.0.0.0' allows other devices on your Wi-Fi to connect
    app.run(host='0.0.0.0', port=5000, debug=True)