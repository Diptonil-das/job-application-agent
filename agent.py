from langchain.agents import create_agent
from langchain_ollama import ChatOllama

from tools.job_description import analyze_job_description
from tools.resume_matcher import match_resume_to_job


model = ChatOllama(
    model="qwen3:8b",
    temperature=0
)

agent = create_agent(
    model=model,
    tools=[
        analyze_job_description,
        match_resume_to_job
    ],
    system_prompt="""
    You are a Job Application Agent.
    Help users analyze job descriptions, compare resumes with job roles,
    identify missing skills, and suggest ways to improve applications.

    Always use the available tools when analyzing jobs or resume matches.
    Give practical, beginner-friendly, career-focused advice.
    """
)


if __name__ == "__main__":
    sample_resume = '''
    Python AI Developer with experience in LangChain, Streamlit, GitHub,
    Ollama, Qwen, machine learning, local LLM applications, and AI portfolio projects.
    '''

    sample_job = '''
    We are hiring a Python AI Developer with LangChain, Streamlit,
    machine learning, GitHub, Linux, and Docker experience.
    '''

    response = agent.invoke({
        "messages": [
            {
                "role": "user",
                "content": f"""
Analyze this job and compare it with my resume.

RESUME:
{sample_resume}

JOB:
{sample_job}
"""
            }
        ]
    })

    print(response["messages"][-1].content)
