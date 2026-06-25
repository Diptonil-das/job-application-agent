from langchain.tools import tool

COMMON_SKILLS = [
    "python",
    "sql",
    "machine learning",
    "deep learning",
    "langchain",
    "streamlit",
    "pandas",
    "numpy",
    "pytorch",
    "tensorflow",
    "react",
    "next.js",
    "git",
    "github",
    "docker",
    "aws",
    "linux",
    "ollama",
    "qwen",
    "faiss",
    "scikit-learn"
]


@tool
def analyze_job_description(job_description: str) -> str:
    """Analyze a job description and extract important technical skills."""

    jd = job_description.lower()

    detected_skills = [
        skill for skill in COMMON_SKILLS
        if skill in jd
    ]

    return f"""
Job Description Analysis

Detected Skills:
{detected_skills if detected_skills else "No common skills detected"}

Suggested Focus:
Highlight matching projects, technical skills, certifications, and practical experience that align with these requirements.
"""
