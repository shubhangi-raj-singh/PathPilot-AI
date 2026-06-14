# 🚀 PathPilot AI

PathPilot is an AI-powered career guidance assistant that helps users understand their skills, plan learning paths, and build career direction in a structured way.

It acts like a personalized AI mentor that breaks down career goals into clear actionable steps.

---

# 💡 Problem

Students often struggle with:
- Choosing the right career direction
- Understanding skill gaps
- Planning a structured roadmap
- Finding relevant projects
- Interview preparation

PathPilot solves this by generating personalized AI-driven career guidance.

---

# 🧠 Solution

PathPilot provides:
- Career Analysis
- Skill Gap Analysis
- Learning Roadmaps
- Project Suggestions
- Interview Preparation Plans
- Progress Milestones

Everything is personalized based on user input.

---

# 🧩 Microsoft IQ Integration

This project implements a lightweight **Foundry IQ-style retrieval system**.

Instead of directly sending user input to the LLM, the system first retrieves relevant context from a structured knowledge base.

### Flow:
User Input → Knowledge Base Retrieval → Context Injection → LLM Response

### Components:
- faq.json (knowledge base)
- retriever.py (search layer)
- context-aware prompts

### Why:
- Reduces hallucination
- Improves accuracy
- Ensures grounded AI responses

---

# 🏗 Architecture

Frontend (React)
→ FastAPI Backend
→ Retrieval Layer (IQ Simulation)
→ Knowledge Base (FAQ JSON)
→ Groq LLM (LLaMA 3.3)
→ Response

---

# ⚙️ Tech Stack

Frontend:
- React + Vite

Backend:
- FastAPI
- Python

AI:
- Groq API (LLaMA 3.3)
- Custom Retrieval System

---

# 📁 Structure

backend/
 ├── knowledge_base/
 │     ├── faq.json
 │     ├── help.txt
 │     ├── rules.txt
 ├── retriever.py
 ├── main.py

---

# 🔍 Features

- AI Career Mentor
- Skill Gap Detection
- Roadmap Generator
- Project Suggestions
- Interview Preparation
- Progress Tracking
- Knowledge-based grounded responses

---

# 🧠 How it works

1. User enters profile or question
2. System searches FAQ knowledge base
3. Relevant context is extracted
4. Context is added into LLM prompt
5. Final response is generated

---

# 📌 Future Scope

- Semantic search upgrade (embeddings)
- User memory system
- Real-time job market integration
- Better personalization

---

# 👩‍💻 Author

Built as part of an AI hackathon project.

---

# ⚡ Note

PathPilot focuses on structured career guidance rather than just chatbot-style answers.

## Architecture Diagram

![Architecture](docs/architecture.png)