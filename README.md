# ✨ AI Resume Genius | Premium Resume Builder

AI Resume Genius is a modern, high-performance web application designed to help job seekers create perfectly tailored, ATS-optimized resumes in seconds. Using advanced AI parsing and generation, it transforms the stressful task of resume writing into a seamless, guided experience.

![App Screenshot](/final_resume_preview.png)

## 🚀 Key Features

- **📂 Smart AI Parsing**: Upload your existing PDF resume and let the AI automatically extract your details, Experience, Education, and Skills into the form.
- **🎯 Contextual Tailoring**: Paste any Job Description (JD), and the AI will architect a custom resume that highlights your most relevant skills and matching keywords.
- **🛠️ Multi-Draft Management**: Create, switch between, and manage multiple resume versions for different applications directly in the sidebar.
- **📑 Professional PDF Export**: Download a recruiter-ready, ATS-friendly PDF with one click—no more messy markdown or manual formatting.
- **✨ Premium UI/UX**: futuristic dark-mode dashboard with a glassmorphism design for a superior user experience.

## 🛠️ Tech Stack

- **Backend/Frontend**: [Streamlit](https://streamlit.io/) (Python)
- **AI Engine**: [OpenAI GPT-4o-mini](https://openai.com/)
- **Document Processing**: `pypdf` for extraction & `xhtml2pdf` for export.
- **Modularity**: Clean, package-based architecture (`src/` modules).

## 📦 Installation & Setup

### 1. Clone the repository
```bash
git clone https://github.com/NivethaBaskar/ResumeGenerator-langchain.git
cd ResumeGenerator-langchain
```

### 2. Set up a virtual environment (Recommended)
```bash
python -m venv venv
source venv/bin/activate  # On Windows use `venv\Scripts\activate`
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables
Create a `.env` file in the root directory and add your OpenAI API key:
```env
OPENAI_API_KEY=your_sk_key_here
```

### 5. Run the Application
```bash
streamlit run app.py
```

## 📂 Project Structure

```text
├── app.py                # Main Streamlit entrance
├── src/                  # Core logic package
│   ├── ai.py             # AI Generation & Prompts
│   ├── state.py          # Session & Draft management
│   ├── styles.py         # Custom CSS & UI Tokens
│   ├── pdf.py            # PDF text extraction
│   └── exporter.py       # PDF/Markdown export logic
├── requirements.txt      # Python dependencies
└── .env                  # API configuration (local only)
```

## 🤝 Contributing

Contributions are welcome! Feel free to open an issue or submit a pull request if you have ideas for new templates or features.

---
Built with ❤️ by Nivetha Baskar
