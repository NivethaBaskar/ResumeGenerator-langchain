import streamlit as st
import os
import json
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def call_ai(prompt, system_prompt="You are a professional resume writer."):
    if not os.getenv("OPENAI_API_KEY"):
        st.error("API Key missing! Please set OPENAI_API_KEY in .env file.")
        return None
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7
        )
        return response.choices[0].message.content
    except Exception as e:
        st.error(f"AI Error: {str(e)}")
        return None

def parse_resume_text(text):
    prompt = f"""
    Extract the following information from this resume text into valid JSON format.
    If information is missing, leave the field empty string.
    
    JSON Structure:
    {{
      "basic": {{ "fullName": "", "email": "", "phone": "", "links": "" }},
      "experience": [ {{ "company": "", "role": "", "duration": "", "responsibilities": "", "technologies": "" }} ],
      "education": [ {{ "degree": "", "college": "", "year": "" }} ],
      "skills": {{ "technical": "", "tools": "", "certifications": "" }}
    }}
    
    Resume Text:
    {text}
    """
    result = call_ai(prompt, "You are an expert resume parser. Respond ONLY with valid JSON.")
    if result:
        try:
            # Clean possible markdown wrap
            clean_json = result.replace("```json", "").replace("```", "").strip()
            return json.loads(clean_json)
        except:
            return None
    return None

def generate_optimized_resume(draft):
    prompt = f"""
    You are a professional resume writer with expertise in ATS-optimized resumes.
    Generate a clean, professional resume based on the given user details.

    Tailor for: {draft['role']['title']} at {draft['role']['company']}
    JD: {draft['role']['jd']}

    User Data:
    {json.dumps(draft, indent=2)}

    Requirements:
    - Use strong action verbs
    - Quantify achievements
    - Highlights relevant skills
    Return in clean markdown.
    """
    result = call_ai(prompt)
    if result:
        # Clean possible markdown wrap
        return result.replace("```markdown", "").replace("```", "").strip()
    return None
