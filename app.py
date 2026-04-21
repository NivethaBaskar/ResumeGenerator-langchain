import streamlit as st
import json
import markdown
from src.styles import apply_styles
from src.state import init_state, create_new_draft, get_current_draft
from src.ai import parse_resume_text, generate_optimized_resume
from src.pdf import extract_text_from_pdf
from src.exporter import generate_pdf

# --- Config & Setup ---
st.set_page_config(
    page_title="AI Resume Genius | Premium Resume Builder",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Apply Custom Styles
apply_styles()

# Initialize State
init_state()

# --- Sidebar ---
with st.sidebar:
    st.title("✨ ResumeGenius")
    st.markdown("---")
    
    st.subheader("Your Drafts")
    for draft_item in st.session_state.drafts:
        btn_label = f"📄 {draft_item['name']}"
        if st.session_state.current_draft_id == draft_item['id']:
            btn_label = f"👉 {draft_item['name']}"
            
        if st.button(btn_label, key=draft_item['id']):
            st.session_state.current_draft_id = draft_item['id']
            st.rerun()
            
    if st.button("➕ New Draft", use_container_width=True):
        create_new_draft()
        st.rerun()
        
    st.markdown("---")
    st.info("💡 Pro Tip: Upload your current resume to auto-fill the form.")

# --- Main App Flow ---
draft = get_current_draft()

# Progress UI
cols = st.columns(6)
steps_labels = ["Basic", "Role", "Experience", "Education", "Skills", "Preview"]
for i, label in enumerate(steps_labels):
    with cols[i]:
        active = (i + 1 == st.session_state.step)
        done = (i + 1 < st.session_state.step)
        color = "#6366f1" if active else ("#10b981" if done else "#94a3b8")
        st.markdown(f"<div style='text-align: center; color: {color}; border-bottom: 2px solid {color}; padding-bottom: 5px; font-weight: bold;'>{label}</div>", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# --- STEP 1: Basic Information ---
if st.session_state.step == 1:
    st.header("Basic Information")
    
    # Upload Feature
    with st.expander("📂 Have an existing resume? Upload to auto-fill", expanded=True):
        uploaded_file = st.file_uploader("Choose a PDF file", type="pdf")
        if uploaded_file and st.button("🚀 Smart Parse Resume", use_container_width=True):
            with st.spinner("Analyzing your resume with AI..."):
                text = extract_text_from_pdf(uploaded_file)
                if text:
                    parsed_data = parse_resume_text(text)
                    if parsed_data:
                        draft['basic'] = parsed_data.get('basic', draft['basic'])
                        draft['experience'] = parsed_data.get('experience', draft['experience'])
                        draft['education'] = parsed_data.get('education', draft['education'])
                        draft['skills'] = parsed_data.get('skills', draft['skills'])
                        st.success("Resume parsed successfully! Check the fields below.")
                        st.rerun()
                else:
                    st.error("Could not extract text from the PDF. Please try another file.")

    c1, c2 = st.columns(2)
    draft['basic']['fullName'] = c1.text_input("Full Name", draft['basic']['fullName'])
    draft['basic']['email'] = c2.text_input("Email Address", draft['basic']['email'])
    draft['basic']['phone'] = c1.text_input("Phone Number", draft['basic']['phone'])
    draft['basic']['links'] = c2.text_input("LinkedIn / Portfolio URL", draft['basic']['links'])

# --- STEP 2: Target Role ---
elif st.session_state.step == 2:
    st.header("Target Role & Job Description")
    c1, c2 = st.columns(2)
    draft['role']['title'] = c1.text_input("Target Job Title", draft['role']['title'])
    draft['role']['company'] = c2.text_input("Target Company Name", draft['role']['company'])
    draft['role']['jd'] = st.text_area("Paste the Job Description (JD) here", draft['role']['jd'], height=300)

# --- STEP 3: Experience ---
elif st.session_state.step == 3:
    st.header("Work Experience")
    
    if st.button("➕ Add Role"):
        draft['experience'].append({"company": "", "role": "", "duration": "", "responsibilities": "", "technologies": ""})
        
    for i, exp in enumerate(draft['experience']):
        with st.container():
            st.markdown(f"<div class='stCard'>", unsafe_allow_html=True)
            c1, c2 = st.columns(2)
            exp['company'] = c1.text_input(f"Company {i+1}", exp['company'], key=f"comp_{i}")
            exp['role'] = c2.text_input(f"Role {i+1}", exp['role'], key=f"role_{i}")
            exp['duration'] = c1.text_input(f"Duration", exp['duration'], key=f"dur_{i}")
            exp['technologies'] = c2.text_input(f"Technologies used", exp['technologies'], key=f"tech_{i}")
            exp['responsibilities'] = st.text_area(f"Responsibilities", exp['responsibilities'], key=f"resp_{i}", height=120)
            
            if st.button(f"🗑️ Remove", key=f"rem_exp_{i}"):
                draft['experience'].pop(i)
                st.rerun()
            st.markdown("</div>", unsafe_allow_html=True)

# --- STEP 4: Education ---
elif st.session_state.step == 4:
    st.header("Education")
    if st.button("➕ Add Education"):
        draft['education'].append({"degree": "", "college": "", "year": ""})
        
    for i, edu in enumerate(draft['education']):
        with st.container():
            st.markdown(f"<div class='stCard'>", unsafe_allow_html=True)
            c1, c2, c3 = st.columns([2, 2, 1])
            edu['degree'] = c1.text_input(f"Degree", edu['degree'], key=f"deg_{i}")
            edu['college'] = c2.text_input(f"College/University", edu['college'], key=f"col_{i}")
            edu['year'] = c3.text_input(f"Year", edu['year'], key=f"year_{i}")
            
            if st.button(f"🗑️ Remove", key=f"rem_edu_{i}"):
                draft['education'].pop(i)
                st.rerun()
            st.markdown("</div>", unsafe_allow_html=True)

# --- STEP 5: Skills ---
elif st.session_state.step == 5:
    st.header("Skills & Extra")
    draft['skills']['technical'] = st.text_input("Technical Skills (Comma separated)", draft['skills']['technical'])
    draft['skills']['tools'] = st.text_input("Tools & Frameworks", draft['skills']['tools'])
    draft['skills']['certifications'] = st.text_area("Certifications / Achievements", draft['skills']['certifications'], height=150)

# --- STEP 6: Preview & Export ---
elif st.session_state.step == 6:
    st.header("Preview & AI Optimization")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("ATS Score", f"{draft['ats_stats']['score']}%")
    with col2:
        st.metric("Keywords", f"{draft['ats_stats']['matched']}/{draft['ats_stats']['total']}")
    with col3:
        if st.button("🪄 Optimize with AI", use_container_width=True):
            with st.spinner("Generating tailored, ATS-friendly resume..."):
                optimized_resume = generate_optimized_resume(draft)
                if optimized_resume:
                    draft['resume_markdown'] = optimized_resume
                    
                    # Mocking ATS scoring for demo
                    draft['ats_stats']['score'] = 85
                    draft['ats_stats']['matched'] = 12
                    draft['ats_stats']['total'] = 15
                    st.success("Resume Optimized!")
                    st.rerun()

    if draft['resume_markdown']:
        st.markdown("### Resume Preview")
        st.markdown(f'<div class="preview-container">{markdown.markdown(draft["resume_markdown"])}</div>', unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)
        
        c1, c2 = st.columns(2)
        with c1:
            st.download_button("📥 Download as PDF", generate_pdf(draft['resume_markdown']), f"{draft['name']}.pdf", "application/pdf", use_container_width=True)
        with c2:
            st.download_button("📄 Download as Markdown", draft['resume_markdown'], f"{draft['name']}.md", "text/markdown", use_container_width=True)
    else:
        st.warning("Click 'Optimize with AI' to generate your tailored resume preview.")

# --- Navigation Bar ---
st.markdown("---")
n1, n2, n3 = st.columns([1, 4, 1])
if st.session_state.step > 1:
    if n1.button("⬅️ Previous", use_container_width=True):
        st.session_state.step -= 1
        st.rerun()

if st.session_state.step < 6:
    if n3.button("Next ➡️", use_container_width=True):
        st.session_state.step += 1
        st.rerun()
