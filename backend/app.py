from fastapi import FastAPI
from pydantic import BaseModel
from dotenv import load_dotenv
from fastapi.middleware.cors import CORSMiddleware
import os
import uvicorn
from groq import Groq

from retriever import foundry_iq_retrieve

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "https://pathpilot-ai-pi.vercel.app"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)


class UserInput(BaseModel):
    name: str
    skills: str
    interests: str
    goal: str


class ToolInput(BaseModel):
    skills: str
    interests: str
    about: str


@app.get("/")
def home():
    return {"message": "PathPilot AI Backend Running"}


def get_iq_context(text: str):
    return foundry_iq_retrieve(text)


@app.post("/generate-roadmap")
def generate_roadmap(data: UserInput):
    
    iq_context = get_iq_context(data.goal)

    prompt = f"""
Student Name: {data.name}
Skills: {data.skills}
Interests: {data.interests}
Career Goal: {data.goal}

Knowledge Base Context (Foundry IQ Layer):
{iq_context}

Act as an expert AI Career Mentor.
Generate highly personalized output.

Use the student's actual name naturally in the report.

Avoid generic advice.

Provide practical recommendations.

Make response professional, structured and career-focused. 

Generate a personalized career report that is detailed but easy for a college student to understand. 

Rules:
- Use the student's actual skills, interests, background, and career goals.
- Give practical and genuinely personalized recommendations.
- Write in simple, easy-to-understand English suitable for college students.
- Use short, natural sentences and familiar words.
- Explain technical terms in simple language.
- Sound like a friendly, experienced career mentor, not a formal corporate report.
- Keep explanations detailed but easy to understand.
- Explain WHY each recommendation matters.
- Avoid generic advice, unnecessary technical jargon, and complicated vocabulary.
- Do not make assumptions about the student's knowledge, study hours, or experience.
- Use clear headings and simple bullet points.
- Do not use horizontal separators (---).
- Avoid tables unless absolutely necessary.
- Do not add unnecessary decorative formatting.
- Keep the report organized, readable, practical, and student-friendly.
- Use the student's actual name naturally, without repeating it in every paragraph.

Format:

## 🎯 Career Analysis
- Provide a detailed evaluation of how their current background aligns with the goal. 
- Analyze strengths and specific industry opportunities.

## 📚 Skill Gap Analysis
- Clearly separate the student's existing skills from the skills they still need to learn.
- Provide a prioritized learning order with reasoning for each skill.

## 🗺 Learning Roadmap
### Month 1-2: Foundation & Core Tech
- Deep dive into topics, specific libraries/tools, and resources to use.

### Month 3-4: Intermediate Application
- Practical implementations and advanced concepts.

### Month 5-6: Specialization & Mastery
- Advanced projects, industry trends, and portfolio solidification.

## 🚀 Recommended Projects
- Provide 3 high-impact portfolio projects. 
- Include: Project Name, Skills Learned, Technical Stack, and a brief "How to build it" summary.

## 🎤 Interview Strategy
- Provide detailed advice on technical topics to master.
- Tips for project explanations and resume highlights for recruiters.

## 📈 Progress Milestones
- Define separate and realistic goals for 30, 60, 90, and 180 days.
- Present each milestone under its own heading with clear action steps and measurable outcomes.
- Use simple bullet points instead of tables.
"""

    completion = client.chat.completions.create(
        messages=[{"role": "user", "content": prompt}], 
        model="openai/gpt-oss-120b",
    )
      
    return {
        "roadmap": completion.choices[0].message.content
    }


@app.post("/career-analysis")
def career_analysis(data: ToolInput):

    iq_context = get_iq_context(data.about)

    prompt = f"""
Skills: {data.skills}
Interests: {data.interests}
About Student (Background/Context): {data.about}

Knowledge Base Context (Foundry IQ Layer):
{iq_context}

Generate personalized and actionable insights.
...
Writing and Formatting Rules:
- Write in simple, easy-to-understand English.
- Use clear headings for different topics.
- Keep every point separate.
- Use short paragraphs and bullet points.
- Explain each recommendation clearly.
- Avoid combining multiple topics into one paragraph.
- Do not use Markdown tables.
- Do not use pipe symbols (|) for formatting.
- Do not use horizontal separators (---).
- Do not include HTML entities such as &#x20;.
- Keep the response readable and student-friendly.
- Do not repeat the same information unnecessarily.
"""

    completion = client.chat.completions.create(
        messages=[{"role": "user", "content": prompt}],
        model="openai/gpt-oss-120b",
    )

    return {"result": completion.choices[0].message.content}


@app.post("/skill-gap")
def skill_gap(data: ToolInput):

    iq_context = get_iq_context(data.about)

    prompt = f"""
Skills: {data.skills}
Interests: {data.interests}
About Student (Background/Context): {data.about}

Knowledge Base Context (Foundry IQ Layer):
{iq_context}

Generate personalized and actionable insights.
...
Writing and Formatting Rules:
- Write in simple, easy-to-understand English.
- Use clear headings for different topics.
- Keep every point separate.
- Use short paragraphs and bullet points.
- Explain each recommendation clearly.
- Avoid combining multiple topics into one paragraph.
- Do not use Markdown tables.
- Do not use pipe symbols (|) for formatting.
- Do not use horizontal separators (---).
- Do not include HTML entities such as &#x20;.
- Keep the response readable and student-friendly.
- Do not repeat the same information unnecessarily.
"""

    completion = client.chat.completions.create(
        messages=[{"role": "user", "content": prompt}],
        model="openai/gpt-oss-120b",
    )

    return {"result": completion.choices[0].message.content}


@app.post("/roadmap-builder")
def roadmap_builder(data: ToolInput):

    iq_context = get_iq_context(data.about)

    prompt = f"""
Skills: {data.skills}
Interests: {data.interests}
About Student (Background/Context): {data.about}

Knowledge Base Context (Foundry IQ Layer):
{iq_context}

Generate structured roadmap.
...
Writing and Formatting Rules:
- Write in simple, easy-to-understand English.
- Use clear headings for different topics.
- Keep every point separate.
- Use short paragraphs and bullet points.
- Explain each recommendation clearly.
- Avoid combining multiple topics into one paragraph.
- Do not use Markdown tables.
- Do not use pipe symbols (|) for formatting.
- Do not use horizontal separators (---).
- Do not include HTML entities such as &#x20;.
- Keep the response readable and student-friendly.
- Do not repeat the same information unnecessarily.
"""

    completion = client.chat.completions.create(
        messages=[{"role": "user", "content": prompt}],
        model="openai/gpt-oss-120b",
    )

    return {"result": completion.choices[0].message.content}


@app.post("/project-recommender")
def project_recommender(data: ToolInput):

    iq_context = get_iq_context(data.about)

    prompt = f"""
Skills: {data.skills}
Interests: {data.interests}
About Student (Background/Context): {data.about}

Knowledge Base Context (Foundry IQ Layer):
{iq_context}

Generate project ideas.
...
Writing and Formatting Rules:
- Write in simple, easy-to-understand English.
- Use clear headings for different topics.
- Keep every point separate.
- Use short paragraphs and bullet points.
- Explain each recommendation clearly.
- Avoid combining multiple topics into one paragraph.
- Do not use Markdown tables.
- Do not use pipe symbols (|) for formatting.
- Do not use horizontal separators (---).
- Do not include HTML entities such as &#x20;.
- Keep the response readable and student-friendly.
- Do not repeat the same information unnecessarily.
"""

    completion = client.chat.completions.create(
        messages=[{"role": "user", "content": prompt}],
        model="openai/gpt-oss-120b",
    )

    return {"result": completion.choices[0].message.content}


@app.post("/interview-planner")
def interview_planner(data: ToolInput):

    iq_context = get_iq_context(data.about)

    prompt = f"""
Skills: {data.skills}
Interests: {data.interests}
About Student (Background/Context): {data.about}

Knowledge Base Context (Foundry IQ Layer):
{iq_context}

Generate interview plan.
...
Writing and Formatting Rules:
- Write in simple, easy-to-understand English.
- Use clear headings for different topics.
- Keep every point separate.
- Use short paragraphs and bullet points.
- Explain each recommendation clearly.
- Avoid combining multiple topics into one paragraph.
- Do not use Markdown tables.
- Do not use pipe symbols (|) for formatting.
- Do not use horizontal separators (---).
- Do not include HTML entities such as &#x20;.
- Keep the response readable and student-friendly.
- Do not repeat the same information unnecessarily.
"""

    completion = client.chat.completions.create(
        messages=[{"role": "user", "content": prompt}],
        model="openai/gpt-oss-120b",
    )

    return {"result": completion.choices[0].message.content}


@app.post("/progress-tracker")
def progress_tracker(data: ToolInput):

    iq_context = get_iq_context(data.about)

    prompt = f"""
Skills: {data.skills}
Interests: {data.interests}
About Student (Background/Context): {data.about}

Knowledge Base Context (Foundry IQ Layer):
{iq_context}

Generate milestones.
...
Writing and Formatting Rules:
- Write in simple, easy-to-understand English.
- Use clear headings for different topics.
- Keep every point separate.
- Use short paragraphs and bullet points.
- Explain each recommendation clearly.
- Avoid combining multiple topics into one paragraph.
- Do not use Markdown tables.
- Do not use pipe symbols (|) for formatting.
- Do not use horizontal separators (---).
- Do not include HTML entities such as &#x20;.
- Keep the response readable and student-friendly.
- Do not repeat the same information unnecessarily.
"""

    completion = client.chat.completions.create(
        messages=[{"role": "user", "content": prompt}],
        model="openai/gpt-oss-120b",
    )

    return {"result": completion.choices[0].message.content}