import streamlit as st
from agent import agent

st.set_page_config(
    page_title="Job Application Agent",
    layout="wide"
)

st.title("💼 AI Job Application Agent")
st.write(
    "Analyze job descriptions, compare them with your resume, and receive AI-powered career recommendations."
)

resume_text = st.text_area(
    "Paste Your Resume",
    height=250
)

job_description = st.text_area(
    "Paste Job Description",
    height=250
)

if st.button("Analyze Application"):
    if not resume_text.strip() or not job_description.strip():
        st.warning("Please provide both your resume and the job description.")
    else:
        with st.spinner("Analyzing..."):

            response = agent.invoke(
                {
                    "messages": [
                        {
                            "role": "user",
                            "content": f"""
Analyze this application.

RESUME:
{resume_text}

JOB:
{job_description}
"""
                        }
                    ]
                }
            )

        st.subheader("Analysis")
        st.write(response["messages"][-1].content)
