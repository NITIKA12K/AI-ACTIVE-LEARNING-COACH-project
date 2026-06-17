import streamlit as st
from groq import Groq

client = Groq(api_key="YOUR API KEY")

class Resume:
    def __init__(self, resume_text, target_role, experience_level):
        self.resume_text = resume_text
        self.target_role = target_role
        self.experience_level = experience_level

    def build_prompt(self):
        return f"""
Analyze this resume:

Target Role: {self.target_role}
Experience: {self.experience_level}

Resume:
{self.resume_text}

Give:
- Strengths
- Weaknesses
- Missing skills
- Suggestions
- ATS score
"""

def get_ai_response(prompt):
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content


# ---------------- UI ----------------
st.title("AI Resume Analyzer")

file_path = st.text_input("Enter Resume File Path")
target_role = st.text_input("Enter Target Role")
experience_level = st.text_input("Enter Experience Level")

if st.button("Analyze Resume"):

    if file_path:

        with open(file_path, "r", encoding="utf-8") as f:
            resume_text = f.read()

        resume = Resume(resume_text, target_role, experience_level)

        prompt = resume.build_prompt()

        result = get_ai_response(prompt)

        st.write(result)

    else:
        st.warning("Please enter file path")
    