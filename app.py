import streamlit as st
import google.generativeai as genai  # type: ignore
import os
import PyPDF2 as pdf  # type: ignore
from dotenv import load_dotenv
import json
import re

load_dotenv()  # Load environment variables

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

# Function to get response from Gemini AI
def get_gemini_response(input):
    model = genai.GenerativeModel('gemini-1.5-pro')
    response = model.generate_content(input)
    if response.text:
        return response.text.strip()  # Clean response text
    return "Error: No response from Gemini API."

# Extract text from uploaded PDF
def input_pdf_text(uploaded_file):
    reader = pdf.PdfReader(uploaded_file)
    text = ""
    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text + "\n"
    return text.strip()

# Extract match percentage from AI response
def extract_match_score(response_text):
    match = re.search(r"Match Score: (\d+)%", response_text)
    return int(match.group(1)) if match else None

# Extract missing keywords
def extract_missing_keywords(response_text):
    match = re.search(r"Missing Keywords: (.+)", response_text)
    return match.group(1).split(", ") if match else []

# Extract job recommendations from AI response
def extract_job_recommendations(response_text):
    match = re.search(r"Recommended Jobs: (.+)", response_text)
    return match.group(1).split(", ") if match else []

# Check for plagiarism
def check_plagiarism(resume_text):
    # Simulating plagiarism detection (can be replaced with actual API)
    plagiarism_phrases = ["lorem ipsum", "sample text", "common phrase"]
    detected = [phrase for phrase in plagiarism_phrases if phrase in resume_text.lower()]
    return detected if detected else None

# Calculate overall score dynamically
def calculate_overall_score(match_score, missing_keywords):
    keyword_penalty = len(missing_keywords) * 2  # Deduct 2 points per missing keyword
    overall_score = match_score - keyword_penalty
    return max(overall_score, 0)  # Ensure non-negative score

# Prompt Template
input_prompt = """
Hey, act like a highly skilled ATS (Applicant Tracking System)
with deep expertise in tech fields such as Software Engineering, Data Science, 
Data Analytics, and Big Data Engineering.

Your task is to evaluate the resume based on the given job description.
Consider that the job market is very competitive, and provide the best assistance 
to improve the resume.

### Requirements:
- Assign a **JD Match Percentage (%)** based on similarity.
- Identify **Missing Keywords** with high accuracy.
- Provide a **Profile Summary** suggesting improvements.
- Suggest **Job Recommendations** based on resume skills and experience.

### Resume:
{resume_text}

### Job Description:
{job_description}

### **Response Format:**
Provide the response in the following format (no extra text, no JSON):

---
Match Score: XX%  
Missing Keywords: keyword1, keyword2, keyword3  
Recommended Jobs: job1, job2, job3  
Profile Summary: Your resume highlights XYZ but could be improved by ABC.
---
"""

# Streamlit App
st.title(" 🔍 Smart ATS")
st.subheader("🚀 Improve Your Resume for ATS ")

jd = st.text_area("📄 Paste the Job Description")
uploaded_file = st.file_uploader("📂 Upload Your Resume (PDF)", type="pdf", help="Upload a valid PDF file")

submit = st.button("Analyze Resume")

if submit:
    if uploaded_file is not None:
        text = input_pdf_text(uploaded_file)

        # Format the prompt with resume & job description
        formatted_prompt = input_prompt.format(resume_text=text, job_description=jd)

        response = get_gemini_response(formatted_prompt)

        # Extract match score, missing keywords, and job recommendations
        match_score = extract_match_score(response)
        missing_keywords = extract_missing_keywords(response)
        recommended_jobs = extract_job_recommendations(response)
        plagiarism_result = check_plagiarism(text)

        if match_score is not None:
            st.subheader("📊 ATS Evaluation Results:")
            st.write(f"✅ **Match Score:** {match_score}%")
            st.write(f"🔍 **Missing Keywords:** {', '.join(missing_keywords) if missing_keywords else 'None'}")

            st.write("---")
            st.subheader("📢 Profile Summary & Suggestions:")
            st.text(response.split("Profile Summary:")[1].strip() if "Profile Summary:" in response else "No summary available.")

            st.write("---")
            st.subheader("💼 Recommended Jobs Based on Your Resume:")
            if recommended_jobs:
                for job in recommended_jobs:
                    st.write(f"🔹 {job}")
            else:
                st.write("No job recommendations found. Please improve resume keywords.")

            st.write("---")
            st.subheader("🛑 Plagiarism Check:")
            if plagiarism_result:
                st.write(f"⚠️ **Potential Plagiarized Phrases Found:** {', '.join(plagiarism_result)}")
            else:
                st.write("✅ No plagiarism detected in the resume.")

        else:
            st.error("⚠️ Error: Unable to extract match score. Please try again.")
