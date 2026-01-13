# 🧠 ATS Resume Analyzer using GenAI

An AI-powered **ATS-friendly Resume Analyzer** that evaluates resumes against job descriptions, provides an ATS score, highlights missing keywords, and suggests AI-based improvements — built using **Python, Streamlit, and Generative AI**.

---

## 🚀 Features

- 📄 Upload resumes in **PDF, DOCX, or TXT** format  
- 📌 Paste Job Description for comparison  
- 📊 ATS Compatibility Score  
- 🔍 Keyword Matching & Skill Gap Analysis  
- 🤖 AI-powered Resume Improvement Suggestions  
- 🧠 JD–Resume similarity analysis  
- 🌐 Interactive UI using Streamlit  

---

## 🛠️ Tech Stack

- **Python**
- **Streamlit** (Frontend & App Framework)
- **Generative AI (LLM API)**
- **NLTK / spaCy** (Text Processing)
- **PyPDF / docx** (Resume Parsing)
- **dotenv** (Environment variables)

---

## 📂 Project Structure
RESUME_ANALYZER/
│
├── app.py # Main Streamlit app
├── resume_parser.py # Resume text extraction
├── ats_checker.py # ATS score logic
├── jd_matcher.py # JD & resume matching
├── ai_improver.py # GenAI resume suggestions
├── file_utils.py # File handling utilities
├── requirements.txt # Project dependencies
├── .gitignore # Ignored files
└── README.md
