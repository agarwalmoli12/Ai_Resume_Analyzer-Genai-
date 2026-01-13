import streamlit as st
from file_utils import save_uploaded_file
from resume_parser import extract_text
from ats_checker import ats_score
from jd_matcher import jd_match
from ai_improver import improve_resume

st.set_page_config(page_title="AI Resume Analyzer", layout="centered")

st.title("🧠 AI Resume Analyzer & Improver")

resume_file = st.file_uploader(
    "Upload Resume (PDF, DOCX, TXT)",
    type=["pdf", "docx", "txt"]
)

jd_text = st.text_area("Paste Job Description (Optional)")

if resume_file:
    file_path = save_uploaded_file(resume_file)
    resume_text = extract_text(file_path)

    st.success(f"Uploaded: {resume_file.name}")

    st.subheader("📊 ATS Score")
    score = ats_score(resume_text)
    st.progress(score / 100)
    st.write(f"Score: **{score}/100**")

    if jd_text:
        st.subheader("🎯 JD Match")
        match = jd_match(resume_text, jd_text)
        st.write(f"Match Percentage: **{match}%**")

    if st.button("✨ Improve Resume using AI"):
        with st.spinner("Analyzing resume..."):
            suggestions = improve_resume(resume_text)
            st.subheader("📝 AI Suggestions")
            st.write(suggestions)
    # Clean up uploaded file
    import os
    os.remove(file_path)    