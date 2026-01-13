import re

SECTIONS = ["experience", "education", "skills", "projects"]

def ats_score(resume_text):
    score = 0
    text = resume_text.lower()

    for section in SECTIONS:
        if section in text:
            score += 20

    keywords = re.findall(r'\b(python|java|ai|ml|sql|flask|django)\b', text)
    score += min(len(keywords) * 2, 20)

    return min(score, 100)
def evaluate_resume(resume_text):
    score = ats_score(resume_text)
    if score >= 80:
        return "Excellent"
    elif score >= 60:
        return "Good"
    elif score >= 40:
        return "Fair"
    else:
        return "Poor"