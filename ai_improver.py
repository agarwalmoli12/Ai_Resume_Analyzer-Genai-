import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

def improve_resume(resume_text):
    prompt = f"""
    You are an ATS resume expert.

    Tasks:
    1. Give resume improvement suggestions
    2. Rewrite weak bullet points
    3. Suggest missing keywords
    4. Improve ATS compatibility

    Resume:
    {resume_text}
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.4
    )

    return response.choices[0].message.content
