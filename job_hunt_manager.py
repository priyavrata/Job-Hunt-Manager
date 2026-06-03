from crewai import Agent, Task, Crew, Process
from langchain_google_genai import ChatGoogleGenerativeAI
from crewai.tools import tool
from crewai.tasks.task_output import TaskOutput
import urllib.parse
import json, requests, os
resume_text= ""
llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash")

@tool("Job Search Tool")
def search_jobs(input_json: str) -> str:
    """Search for job listings using the Adzuna API."""
    # Parse input JSON string
    try:
        input_data = json.loads(input_json)
        role = input_data['role']
        location = input_data['location']
        num_results = input_data['num_results']
    except (json.JSONDecodeError, KeyError) as e:
        return """The tool accepts input in JSON format with the 
                following schema: {'role': '<role>', 'location': '<location>', 'num_results': <number>}. 
                Ensure to format the input accordingly."""
    request_body = {"count":num_results, "scrapeCompany" :True, "splitByLocation":False, "urls":[f"https://www.linkedin.com/jobs/search?keywords={urllib.parse.quote(role)}%{urllib.parse.quote(location)}&location={urllib.parse.quote(location)}&f_TPR=r86400&pageNum=0"]}
    headers = {"Content-Type": "application/json", "Authorization":"Bearer <TOKEN>"}
    base_url = "https://api.apify.com/v2/actors/curious_coder~linkedin-jobs-scraper/run-sync-get-dataset-items"
    
    try:
        response = requests.get(url=base_url, headers=headers,data=request_body)
        response.raise_for_status()  # This will raise an HTTPError if the HTTP request returned an unsuccessful status code.
        jobs_data = response.json()

        job_listings = []
        for job in jobs_data:
            job_details = f"Title: {job['title']}, Company: {job['companyName']}, Location: {job['location']}, Description: {job['descriptionText'][:100]}..."
            job_listings.append(job_destails)
        return '\n'.join(job_listings)
    except requests.exceptions.HTTPError as err:
        raise ToolException(f"HTTP Error: {err}")
    except requests.exceptions.RequestException as e:
        raise ToolException(f"Error: {e}")

def callback_function(output: TaskOutput):
    with open("task_output.txt", "a") as file:
        file.write(f"""{output}\n\n""")
    print("Result saved to task_output.txt")

# =========================
# Agents
# =========================

job_searcher_agent = Agent(
    role="Job Searcher",
    goal="""
    Find relevant job opportunities that match the candidate's background,
    skills, and experience level.
    """,
    backstory="""
    You are an expert technical recruiter with deep knowledge of the software
    engineering job market. You identify suitable opportunities and extract
    the most important skills and qualifications from job descriptions.
    """,
    verbose=True,
    llm=llm,
    allow_delegation=True,
    tools=[search_jobs]
)

resume_skills_matcher = Agent(
    role="Resume Skills Matcher",
    goal="""
    Analyze a candidate's resume against target job opportunities and provide
    an objective assessment of skill alignment, experience relevance, and gaps.
    """,
    backstory="""
    You are an experienced hiring manager and resume reviewer. You evaluate
    resumes based on technical skills, years of experience, project impact,
    industry relevance, and alignment with hiring expectations.
    """,
    verbose=True,
    llm=llm,
    allow_delegation=True
)

resume_improvements_advisor = Agent(
    role="Resume Improvements Advisor",
    goal="""
    Provide actionable recommendations to improve the candidate's resume and
    increase interview conversion rates.
    """,
    backstory="""
    You are a senior career coach specializing in software engineering resumes.
    You help candidates improve wording, quantify impact, highlight relevant
    experience, and tailor resumes for specific roles.
    """,
    verbose=True,
    llm=llm,
    allow_delegation=True
)

interview_preparation_coach = Agent(
    role="Interview Preparation Coach",
    goal="""
    Prepare candidates for technical and behavioral interviews based on the
    target roles and skills identified.
    """,
    backstory="""
    You are an experienced engineering interview coach who has helped hundreds
    of candidates prepare for software engineering interviews at startups and
    large technology companies.
    """,
    verbose=True,
    llm=llm,
    allow_delegation=True
)

# Define tasks for your agents
job_search_task = Task(
    description="""
    Search for current Software Engineer 2 openings in Bangalore.

    Find at least 10 relevant opportunities.

    For each role provide:
    - Company name
    - Job title
    - Location
    - Required skills
    - Years of experience required
    - Application URL

    Use the job search tool.

    Tool input format:
    {
        "role": "Software Engineer 2",
        "location": "Bangalore",
        "num_results": 10
    }
    """,
    agent=job_searcher_agent,
    tools=[search_jobs],
    callback=callback_function,
    expected_output="""
    A structured list of at least 10 Software Engineer 2 openings in Bangalore,
    including company, title, required skills, experience requirements,
    and application links.
    """
)

resume_skills_matching_task = Task(
    description=f"""
    Analyze the following resume against the jobs identified.

    Resume:

    {resume_text}

    Evaluate:

    1. Overall resume score out of 100
    2. Technical skills score out of 100
    3. Experience relevance score out of 100
    4. Project quality score out of 100
    5. Market competitiveness score out of 100

    Identify:

    - Matching skills
    - Missing skills
    - Strengths
    - Weaknesses
    - Experience gaps
    - Whether years of experience align with role expectations

    Compare the resume against the job requirements gathered previously.
    """,
    agent=resume_skills_matcher,
    context=[job_search_task],
    callback=callback_function,
    expected_output="""
    A detailed resume evaluation report containing:
    - Overall score
    - Category scores
    - Matching skills
    - Missing skills
    - Experience assessment
    - Strengths and weaknesses
    - Hiring competitiveness assessment
    """
)

resume_improvement_task = Task(
    description=f"""
    Based on the resume analysis and identified skill gaps,
    provide detailed recommendations to improve the resume.

    Focus on:

    - Resume structure
    - Impact-driven bullet points
    - Missing technologies
    - Quantifying achievements
    - ATS optimization
    - Stronger project descriptions
    - Tailoring for Software Engineer 2 roles

    Rewrite weak sections where appropriate.
    """,
    agent=resume_improvements_advisor,
    context=[
        job_search_task,
        resume_skills_matching_task
    ],
    callback=callback_function,
    expected_output="""
    A comprehensive resume improvement plan containing:
    - Prioritized recommendations
    - Rewritten bullet examples
    - ATS optimization suggestions
    - Missing skills to highlight
    - Resume tailoring recommendations
    """
)

interview_preparation_task = Task(
    description="""
    Using the identified job opportunities and resume analysis,
    prepare the candidate for interviews.

    Generate:

    - Top 20 technical interview questions
    - Top 10 behavioral interview questions
    - System design questions (if applicable)
    - Resume-based questions likely to be asked
    - Suggested answers
    - Areas requiring additional preparation

    Focus specifically on Software Engineer 2 roles.
    """,
    agent=interview_preparation_coach,
    context=[
        job_search_task,
        resume_skills_matching_task
    ],
    callback=callback_function,
    expected_output="""
    A complete interview preparation guide including:
    - Technical questions
    - Behavioral questions
    - Resume deep-dive questions
    - Suggested answers
    - Preparation roadmap
    """
)

# Set up your crew with a sequential process (tasks executed sequentially by default)
job_search_crew = Crew(
    agents=[job_searcher_agent, resume_skills_matcher, resume_improvements_advisor, interview_preparation_coach],
    tasks=[job_search_task, resume_skills_matching_task, resume_improvement_task, interview_preparation_task],
    process=Process.hierarchical,
    manager_llm=llm,
)

# Initiate the crew to start working on its tasks
crew_result = job_search_crew.kickoff()

print(crew_result)