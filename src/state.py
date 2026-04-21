import streamlit as st
import uuid

def init_state():
    if 'drafts' not in st.session_state:
        st.session_state.drafts = []
    if 'current_draft_id' not in st.session_state:
        st.session_state.current_draft_id = None
    if 'step' not in st.session_state:
        st.session_state.step = 1
    
    if not st.session_state.drafts:
        create_new_draft()

def create_new_draft():
    new_id = str(uuid.uuid4())
    new_draft = {
        "id": new_id,
        "name": f"Untitled Draft {len(st.session_state.drafts) + 1}",
        "basic": {"fullName": "", "email": "", "phone": "", "links": ""},
        "role": {"title": "", "company": "", "jd": ""},
        "experience": [],
        "education": [],
        "skills": {"technical": "", "tools": "", "certifications": ""},
        "resume_markdown": "",
        "ats_stats": {"score": 0, "matched": 0, "total": 0}
    }
    st.session_state.drafts.append(new_draft)
    st.session_state.current_draft_id = new_id
    st.session_state.step = 1

def get_current_draft():
    if not st.session_state.drafts:
        create_new_draft()
    return next((d for d in st.session_state.drafts if d['id'] == st.session_state.current_draft_id), st.session_state.drafts[0])
