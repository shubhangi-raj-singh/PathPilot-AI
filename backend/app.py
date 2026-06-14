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

Use student's actual name throughout the report.

Avoid generic advice.

Provide practical recommendations.

Make response professional, structured and career-focused. 

Generate a highly personalized, deep-dive Career Intelligence Report. 

Rules:
- Provide comprehensive explanations for every recommendation.
- Use the student's actual skills, interests, and goals to build a unique path.
- Mention specific tools, frameworks, and industry-standard certifications.
- Explain the logic behind each step (The "WHY").
- Maintain a professional, mentorship-focused tone.
- Use Markdown headers, bold text, and structured lists.
- Avoid generic filler text.
- Be thorough and detailed; do not worry about brevity. Provide actionable, high-quality content.

Format:

## 🎯 Career Analysis
- Provide a detailed evaluation of how their current background aligns with the goal. 
- Analyze strengths and specific industry opportunities.

## 📚 Skill Gap Analysis
- Break down Current vs. Missing skills in detail.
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
- Define clear, achievable goals for 30, 60, 90, and 180 days with specific outcome metrics.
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
Skills: {data.skills}
Interests: {data.interests}
About Student (Background/Context): {data.about}

Knowledge Base Context (Foundry IQ Layer):
{iq_context}

Generate personalized and actionable insights.
...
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
Skills: {data.skills}
Interests: {data.interests}
About Student (Background/Context): {data.about}

Knowledge Base Context (Foundry IQ Layer):
{iq_context}

Generate personalized and actionable insights.
...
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
Skills: {data.skills}
Interests: {data.interests}
About Student (Background/Context): {data.about}

Knowledge Base Context (Foundry IQ Layer):
{iq_context}

Generate structured roadmap.
...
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
Skills: {data.skills}
Interests: {data.interests}
About Student (Background/Context): {data.about}

Knowledge Base Context (Foundry IQ Layer):
{iq_context}

Generate project ideas.
...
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
Skills: {data.skills}
Interests: {data.interests}
About Student (Background/Context): {data.about}

Knowledge Base Context (Foundry IQ Layer):
{iq_context}

Generate interview plan.
...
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
Skills: {data.skills}
Interests: {data.interests}
About Student (Background/Context): {data.about}

Knowledge Base Context (Foundry IQ Layer):
{iq_context}

Generate milestones.
...
"""

    completion = client.chat.completions.create(
        messages=[{"role": "user", "content": prompt}],
        model="llama-3.3-70b-versatile",
    )

    return {"result": completion.choices[0].message.content}