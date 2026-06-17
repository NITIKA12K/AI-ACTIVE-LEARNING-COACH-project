import streamlit as st                      #this whole code is copy on app.py
from groq import Groq
client = Groq(api_key="YOUR API KEY")    #connects my program to groq'servers



class Resume:
    def __init__(self, resume_text, target_role, experience_level):
        self.resume_text =resume_text            #here self.resume_text can be change
        self.target_role = target_role
        self.experience_level = experience_level
    
    def show_resume(self):
        print(self.resume_text)
        print(self.target_role)
        print(self.experience_level)

    def build_prompt(self):
        prompt=f"""You are an expert resume reviewer and career coach.

Your task is to analyze the given resume and provide professional feedback that helps the candidate improve their chances of getting a job.

Target Role: {self.target_role}
Experience Level: {self.experience_level}

Resume:
{self.resume_text}

Please provide the output in the following format:

1. Strengths:
- List key strong points of the resume

2. Weaknesses:
- Mention weak or missing areas

3. Missing Skills:
- Skills that are required for the target role but not present

4. Suggestions for Improvement:
- Clear actionable improvements

5. ATS Score:
- Give a score out of 100 with justification

IMPORTANT RULES:
- Keep the response short and structured
- Do NOT write long paragraphs
- Use bullet points only
- Maximum 5 points per section
- Be concise and professional"""
        return prompt

file_path= input("enter your file_path:")

with open (file_path,"r") as f:
    resume_text=f.read()


print(len(resume_text))
print(resume_text)

target_role= input("enter your role:")
experience_level= input("enter your experience level:")

def get_ai_response(prompt):
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content

    
    
candidate1=Resume(resume_text,target_role,experience_level)
print(candidate1.resume_text)
prompt=candidate1.build_prompt()
st.write(get_ai_response(prompt))
