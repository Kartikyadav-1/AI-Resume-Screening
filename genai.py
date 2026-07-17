import ollama

def analyze_resume(resume_text, job_description):

    prompt = f"""
You are an experienced HR Recruiter.

Analyze the candidate resume based on the job description.

Job Description:
{job_description}

Candidate Resume:
{resume_text}

Do NOT calculate matching skills, missing skills, or ATS score.

Provide the following sections only:

1. Resume Summary
   - Write 3-4 lines summarizing the candidate.

2. Candidate Strengths
   - Give 5 bullet points.

3. Candidate Weaknesses
   - Give 3 bullet points.

4. Five Interview Questions
   - Ask questions based on the candidate's resume.

5. Hiring Recommendation
   - Recommended or Not Recommended.
   - Explain the reason in 3-4 lines.
"""

    response = ollama.chat(
        model="llama3",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]