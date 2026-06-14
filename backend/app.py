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
    context = foundry_iq_retrieve(text)
    if context:
        return context
    return "No relevant knowledge base information found."


@app.post("/generate-roadmap")
def generate_roadmap(data: UserInput):

    iq_context = get_iq_context(data.goal)

    prompt = f"""
You are PathPilot AI Career Mentor.

Use the following knowledge base context (Foundry IQ Layer):
{iq_context}

Student Name: {data.name}
Skills: {data.skills}
Interests: {data.interests}
Career Goal: {data.goal}

Rules:
- Always prioritize knowledge base context first
- If context is insufficient, use reasoning
- Avoid generic advice
- Be structured and professional

Generate a highly personalized Career Intelligence Report.

Format:
## 🎯 Career Analysis
## 📚 Skill Gap Analysis
## 🗺 Learning Roadmap
## 🚀 Recommended Projects
## 🎤 Interview Strategy
## 📈 Progress Milestones
"""

    completion = client.chat.completions.create(
        messages=[{"role": "user", "content": prompt}],
        model="llama-3.3-70b-versatile",
    )

    return {
        "roadmap": completion.choices[0].message.content
    }


@app.post("/career-analysis")
def career_analysis(data: ToolInput):

    iq_context = get_iq_context(data.about)

    prompt = f"""
Knowledge Base Context:
{iq_context}

Skills: {data.skills}
Interests: {data.interests}
About Student: {data.about}

Generate ONLY Career Analysis report.
Keep it under 250 words.
"""

    completion = client.chat.completions.create(
        messages=[{"role": "user", "content": prompt}],
        model="llama-3.3-70b-versatile",
    )

    return {"result": completion.choices[0].message.content}


@app.post("/skill-gap")
def skill_gap(data: ToolInput):

    iq_context = get_iq_context(data.about)

    prompt = f"""
Knowledge Base Context:
{iq_context}

Skills: {data.skills}
Interests: {data.interests}
About Student: {data.about}

Generate ONLY Skill Gap Analysis.
"""

    completion = client.chat.completions.create(
        messages=[{"role": "user", "content": prompt}],
        model="llama-3.3-70b-versatile",
    )

    return {"result": completion.choices[0].message.content}


@app.post("/roadmap-builder")
def roadmap_builder(data: ToolInput):

    iq_context = get_iq_context(data.about)

    prompt = f"""
Knowledge Base Context:
{iq_context}

Skills: {data.skills}
Interests: {data.interests}
About Student: {data.about}

Generate ONLY structured learning roadmap.
"""

    completion = client.chat.completions.create(
        messages=[{"role": "user", "content": prompt}],
        model="llama-3.3-70b-versatile",
    )

    return {"result": completion.choices[0].message.content}


@app.post("/project-recommender")
def project_recommender(data: ToolInput):

    iq_context = get_iq_context(data.about)

    prompt = f"""
Knowledge Base Context:
{iq_context}

Skills: {data.skills}
Interests: {data.interests}
About Student: {data.about}

Generate ONLY 3 project ideas.
"""

    completion = client.chat.completions.create(
        messages=[{"role": "user", "content": prompt}],
        model="llama-3.3-70b-versatile",
    )

    return {"result": completion.choices[0].message.content}


@app.post("/interview-planner")
def interview_planner(data: ToolInput):

    iq_context = get_iq_context(data.about)

    prompt = f"""
Knowledge Base Context:
{iq_context}

Skills: {data.skills}
Interests: {data.interests}
About Student: {data.about}

Generate ONLY Interview Preparation Plan.
"""

    completion = client.chat.completions.create(
        messages=[{"role": "user", "content": prompt}],
        model="llama-3.3-70b-versatile",
    )

    return {"result": completion.choices[0].message.content}


@app.post("/progress-tracker")
def progress_tracker(data: ToolInput):

    iq_context = get_iq_context(data.about)

    prompt = f"""
Knowledge Base Context:
{iq_context}

Skills: {data.skills}
Interests: {data.interests}
About Student: {data.about}

Generate ONLY Progress Milestones.
"""

    completion = client.chat.completions.create(
        messages=[{"role": "user", "content": prompt}],
        model="llama-3.3-70b-versatile",
    )

    return {"result": completion.choices[0].message.content}