import streamlit as st
from resume_parser import (
    extract_text,
    extract_name,
    extract_email,
    extract_phone,
    extract_skills
)

from ranking import (
    calculate_score,
    matching_skills,
    missing_skills
)

from database import (
    insert_candidate,
    get_candidates
)

from genai import analyze_resume

st.set_page_config(
    page_title="AI Resume Screening",
    layout="wide"
)

st.title("📄 AI Resume Screening and Candidate Ranking Tool")

st.write("Upload one or more resumes and compare candidates using ATS Score and AI Resume Analysis.")

uploaded_files = st.file_uploader(
    "Upload Resume(s) (PDF)",
    type=["pdf"],
    accept_multiple_files=True
)

job_description = st.text_area(
    "Enter Job Description",
    height=200
)

if uploaded_files and job_description:

    total_files = len(uploaded_files)

    progress = st.progress(0)

    for index, uploaded_file in enumerate(uploaded_files):

        progress.progress((index + 1) / total_files)

        st.markdown("---")

        st.header(f"📄 Candidate {index + 1}")

        resume_text = extract_text(uploaded_file)

        name = extract_name(resume_text)

        email = extract_email(resume_text)

        phone = extract_phone(resume_text)

        skills = extract_skills(resume_text)

        score = calculate_score(
            skills,
            job_description
        )

        matched = matching_skills(
            skills,
            job_description
        )

        missing = missing_skills(
            skills,
            job_description
        )

        insert_candidate(
            name,
            email,
            phone,
            ", ".join(skills),
            score
        )

        st.success(f"✅ {name}'s Resume Processed Successfully")

        st.subheader("📌 Candidate Information")

        st.write("**Name:**", name)

        st.write("**Email:**", email)

        st.write("**Phone:**", phone)

        st.write("### 🛠 Extracted Skills")

        if skills:
            st.write(", ".join(skills))
        else:
            st.warning("No skills found.")

        st.write("### ✅ Matching Skills")

        if matched:
            st.success(", ".join(matched))
        else:
            st.warning("No matching skills found.")

        st.write("### ❌ Missing Skills")

        if missing:
            st.error(", ".join(missing))
        else:
            st.success("No missing skills.")

        st.write("### 🎯 ATS Matching Score")

        st.progress(score / 100)

        st.write(f"**{score}%**")
        st.subheader("🤖 AI Resume Analysis")

        with st.spinner(f"Analyzing {name}'s Resume..."):

            analysis = analyze_resume(
                resume_text,
                job_description
            )

        st.write(analysis)

        st.markdown("---")

    progress.empty()

    st.success("🎉 All resumes processed successfully!")
    st.markdown("---")

st.header("🏆 Candidate Ranking")

candidates = get_candidates()

if candidates:

    rank = 1

    for candidate in candidates:

        medal = ""

        if rank == 1:
            medal = "🥇"
        elif rank == 2:
            medal = "🥈"
        elif rank == 3:
            medal = "🥉"
        else:
            medal = "🏅"

        st.markdown(f"""
### {medal} Rank #{rank}

**Name:** {candidate[1]}

**Email:** {candidate[2]}

**Phone:** {candidate[3]}

**Skills:** {candidate[4]}

**ATS Score:** **{candidate[5]} %**

---
""")

        rank += 1

else:

    st.info("No candidates available.")
