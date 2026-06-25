from langchain.tools import tool
from tools.job_description import COMMON_SKILLS


@tool
def match_resume_to_job(input_text: str) -> str:
    """
    Compare a resume with a job description.

    Expected format:
    RESUME: <resume text>
    JOB: <job description>
    """

    text = input_text.lower()

    if "resume:" not in text or "job:" not in text:
        return (
            "Please provide input in this format:\n\n"
            "RESUME: <resume text>\n"
            "JOB: <job description>"
        )

    resume_text = text.split("job:")[0].replace("resume:", "")
    job_text = text.split("job:")[1]

    job_skills = [
        skill for skill in COMMON_SKILLS
        if skill in job_text
    ]

    resume_skills = [
        skill for skill in COMMON_SKILLS
        if skill in resume_text
    ]

    matched_skills = [
        skill for skill in job_skills
        if skill in resume_skills
    ]

    missing_skills = [
        skill for skill in job_skills
        if skill not in resume_skills
    ]

    match_score = (
        round(len(matched_skills) / len(job_skills) * 100, 2)
        if job_skills else 0
    )

    return f"""
Resume Match Report

Overall Match Score:
{match_score}%

Matched Skills:
{matched_skills if matched_skills else "None"}

Missing Skills:
{missing_skills if missing_skills else "None"}

Recommendation:
Emphasize matched skills in your resume summary,
projects, and cover letter. Add the missing skills
where you have genuine experience.
"""
