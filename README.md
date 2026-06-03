# AI-Powered Job Search & Career Preparation Crew

An autonomous multi-agent career assistant built with **CrewAI**, **Google Gemini**, and a custom **LinkedIn Job Search Tool** powered by **Apify**.

This project helps software engineering candidates:

* Discover relevant job opportunities
* Analyze resume-job fit
* Receive resume improvement recommendations
* Prepare for technical and behavioral interviews

The workflow is executed through a coordinated team of AI agents operating in a hierarchical CrewAI process.

---

# Features

## Job Discovery

Searches for current job openings matching:

* Target role
* Preferred location
* Desired number of results

Example:

```json
{
  "role": "Software Engineer 2",
  "location": "Bangalore",
  "num_results": 10
}
```

The system extracts:

* Company name
* Job title
* Location
* Skills required
* Experience requirements
* Application links

---

## Resume Evaluation

Analyzes a candidate's resume against discovered opportunities and generates:

### Scores

* Overall Resume Score
* Technical Skills Score
* Experience Relevance Score
* Project Quality Score
* Market Competitiveness Score

### Insights

* Matching skills
* Missing skills
* Strengths
* Weaknesses
* Experience gaps
* Hiring readiness

---

## Resume Improvement Recommendations

Provides actionable suggestions including:

* ATS optimization
* Resume structure improvements
* Impact-driven bullet points
* Achievement quantification
* Missing technologies to learn
* Tailored recommendations for target roles

---

## Interview Preparation

Generates:

* Top technical interview questions
* Behavioral interview questions
* System design questions
* Resume-specific questions
* Suggested answers
* Personalized preparation roadmap

---

# Architecture

```text
                         ┌──────────────────┐
                         │ Manager (Gemini) │
                         └────────┬─────────┘
                                  │
                Hierarchical CrewAI Process
                                  │
 ┌────────────────────────────────┼────────────────────────────────┐
 │                                │                                │
 ▼                                ▼                                ▼

Job Searcher Agent      Resume Skills Matcher      Resume Advisor Agent
       │                         │                         │
       └──────────────► Context Sharing ◄─────────────────┘
                                  │
                                  ▼
                     Interview Preparation Coach
```

---

# Agents

## 1. Job Searcher Agent

### Responsibilities

* Search for relevant job openings
* Extract job requirements
* Identify desired skills
* Gather experience expectations

### Tools

* Job Search Tool (Apify + LinkedIn)

---

## 2. Resume Skills Matcher

### Responsibilities

* Compare resume against job requirements
* Score candidate readiness
* Identify strengths and gaps

---

## 3. Resume Improvements Advisor

### Responsibilities

* Improve ATS compatibility
* Strengthen project descriptions
* Rewrite weak resume sections
* Recommend missing skills

---

## 4. Interview Preparation Coach

### Responsibilities

* Create interview question sets
* Generate preparation plans
* Suggest answers and study topics

---

# Technology Stack

* Python
* CrewAI
* Google Gemini 2.5 Flash
* LangChain
* Apify
* LinkedIn Jobs
* Requests

---

# Installation

## Clone Repository

```bash
git clone https://github.com/yourusername/job-search-crew.git

cd job-search-crew
```

## Create Virtual Environment

```bash
python -m venv venv

source venv/bin/activate
```

Windows:

```bash
venv\Scripts\activate
```

## Install Dependencies

```bash
pip install crewai
pip install langchain-google-genai
pip install requests
```

Or:

```bash
pip install -r requirements.txt
```

---

# Environment Variables

Create a `.env` file:

```env
GOOGLE_API_KEY=your_google_api_key
APIFY_TOKEN=your_apify_token
```

---

# Configuration

Replace:

```python
Authorization: Bearer <TOKEN>
```

with:

```python
Authorization: Bearer YOUR_APIFY_TOKEN
```

or preferably:

```python
Authorization: Bearer {os.getenv("APIFY_TOKEN")}
```

---

# Usage

## Add Resume Content

Populate:

```python
resume_text = """
Your resume content here
"""
```

---

## Run the Crew

```bash
python main.py
```

The workflow executes:

1. Search jobs
2. Analyze resume
3. Generate improvement recommendations
4. Create interview preparation guide

---

# Output

Results are saved to:

```text
task_output.txt
```

Each task appends its output automatically through the callback function.

---

# Workflow

```text
Job Search
    │
    ▼
Resume Analysis
    │
    ▼
Resume Improvement
    │
    ▼
Interview Preparation
    │
    ▼
Final Report
```

---

# Example Outputs

## Job Search Report

```text
Company: Google
Title: Software Engineer II
Location: Bangalore
Skills: Python, Distributed Systems, Kubernetes
Experience: 2-5 years
```

---

## Resume Analysis

```text
Overall Score: 82/100

Strengths:
- Strong backend development experience
- Relevant project portfolio

Missing Skills:
- Kubernetes
- System Design
```

---

## Resume Recommendations

```text
- Quantify project impact
- Add cloud experience
- Improve ATS keyword coverage
```

---

## Interview Preparation

```text
Technical:
1. Explain database indexing.
2. What is eventual consistency?

Behavioral:
1. Tell me about a challenging project.
2. Describe a conflict with a teammate.
```

---

# Known Issues

The current code contains a few bugs that should be fixed before production use:

### Typo in Job Listing Collection

```python
job_listings.append(job_destails)
```

Should be:

```python
job_listings.append(job_details)
```

### Missing ToolException Import

Add:

```python
from crewai.tools import ToolException
```

### Request Payload

The API request currently uses:

```python
requests.get(..., data=request_body)
```

Many APIs expect JSON:

```python
requests.post(..., json=request_body)
```

Verify against the Apify API documentation.

### Empty Resume

```python
resume_text = ""
```

Should be populated with actual resume content.

---

# Future Enhancements

* PDF resume parsing
* Multi-location job search
* Cover letter generation
* Salary benchmarking
* Skill gap learning roadmap
* Automatic resume tailoring
* LinkedIn profile optimization
* Job application tracking dashboard

---

# License

MIT License

---

# Disclaimer

This project is intended for educational and career-assistance purposes. Job availability and hiring requirements may change over time. Always verify information directly from employers before applying.
