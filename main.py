from langchain.tools import tool


COMMON_SKILLS = [
    "python", "sql", "machine learning", "deep learning",
    "langchain", "streamlit", "pandas", "numpy",
    "pytorch", "tensorflow", "react", "next.js",
    "git", "github", "docker", "aws", "linux",
    "ollama", "qwen", "faiss", "scikit-learn"
]


@tool
def analyze_job_description(job_description: str) -> str:
    """Analyze a job description and extract important technical skills."""
    jd = job_description.lower()

    detected_skills = [
        skill for skill in COMMON_SKILLS if skill in jd
    ]

    return f"""
Job Description Analysis:

Detected Skills:
{detected_skills if detected_skills else "No common skills detected"}

Suggested Focus:
Highlight matching projects, tools, and development experience in the resume and cover letter.
"""


@tool
def match_resume_to_job(input_text: str) -> str:
    """Compare resume text and job description text. Input format should be: RESUME: ... JOB: ..."""
    text = input_text.lower()

    if "resume:" not in text or "job:" not in text:
        return "Please provide input in this format: RESUME: <resume text> JOB: <job description>"

    resume_text = text.split("job:")[0].replace("resume:", "")
    job_text = text.split("job:")[1]

    job_skills = [skill for skill in COMMON_SKILLS if skill in job_text]
    resume_skills = [skill for skill in COMMON_SKILLS if skill in resume_text]

    matched_skills = [skill for skill in job_skills if skill in resume_skills]
    missing_skills = [skill for skill in job_skills if skill not in resume_skills]

    if job_skills:
        match_score = round((len(matched_skills) / len(job_skills)) * 100, 2)
    else:
        match_score = 0

    return f"""
Resume Match Report:

Match Score: {match_score}%

Matched Skills:
{matched_skills if matched_skills else "No matched skills found"}

Missing Skills:
{missing_skills if missing_skills else "No missing skills found"}

Recommendation:
Emphasize matched skills in the resume summary, project descriptions, and cover letter.
"""


if __name__ == "__main__":
    sample_resume = """
    Python AI Developer with experience in LangChain, Streamlit, GitHub,
    Ollama, Qwen, machine learning, and local LLM applications.
    """

    sample_job = """
    We are hiring a Python AI Developer with LangChain, Streamlit,
    machine learning, GitHub, Linux, and Docker experience.
    """

    test_input = f"RESUME: {sample_resume} JOB: {sample_job}"

    print(match_resume_to_job.invoke(test_input))
