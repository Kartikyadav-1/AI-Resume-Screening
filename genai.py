import ollama

def analyze_resume(resume_text, job_description):

    # Limit resume length for faster response
    resume_text = resume_text[:3000]

    prompt = f"""
You are an experienced HR Recruiter.

Analyze the candidate resume based on the given job description.

Job Description:
{job_description}

Candidate Resume:
{resume_text}

Do NOT calculate:
- ATS Score
- Matching Skills
- Missing Skills

Provide only these sections:

1. Resume Summary
- Write 3-4 lines.

2. Candidate Strengths
- 5 bullet points.

3. Candidate Weaknesses
- 3 bullet points.

4. Interview Questions
- 5 questions based on the resume.

5. Hiring Recommendation
- Recommended or Not Recommended.
- Explain the reason in 3-4 lines.

Keep the answer short and professional.
"""

    response = ollama.chat(
        model="llama3.2:3b",
        options={
            "temperature": 0.3,
            "num_predict": 250
        },
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]