import os
import PyPDF2
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

def extract_pdf(pdf_path):
    with open(pdf_path, 'rb') as pdf_file:
        text_data = ""
        reader = PyPDF2.PdfReader(pdf_file)
        for page in reader.pages:
            text = page.extract_text()
            if text:
                text_data += text
        
    return text_data

client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

while True:
    user_input = input("Enter your prompt: ")
    prompt = ''
    if not user_input:
        break
    elif any(keyword in user_input.lower().split() for keyword in ["exit", 0, 'quit', 'close']):
        break

    if any(keyword in user_input.lower().split() for keyword in ['resume', 'ats']):
        resume_path = str(input("Enter the name of your resume pdf file with extension: ")).strip()
        resume = extract_pdf(resume_path)
        prompt = user_input + str("\n-----USER RESUME-----\n" + resume)

    if any(keyword in user_input.lower().split() for keyword in ['job description', 'jd', 'compatibility']):
        jd_path = str(input("Enter the name of your job description pdf file with extension: ")).strip()
        job_description = extract_pdf(jd_path)
        prompt = user_input + str("\n-----JOB DESCRIPTION-----\n" + job_description)

    response = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[
        {"role": "system", "content": "You are a professional resume evaluator. Your task is to see user's resume, compare it to the job description, and give: 1. A matching score out of 100, 2. ATS Score, and finally 3. A detailed and comprehensive feedback on areas of improvement of the user. If only the resume is given, you will only rate the resume. If only the job description is given, you will explicitly ask for the resume."},
        {"role": "user", "content": prompt}
    ],
    temperature=0.75,
    max_completion_tokens=65536,
    top_p=0.95,
    reasoning_effort="medium",
    stream=True,
    stop=None
    )

    for chunk in response:
        content = chunk.choices[0].delta.content
        if content:
            print(content, end='')
    print()  