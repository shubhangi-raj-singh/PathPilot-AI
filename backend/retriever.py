import json
import os

def load_kb():
    file_path = os.path.join("knowledge_base", "faq.json")
    
    with open(file_path, "r", encoding="utf-8") as f:
        return json.load(f)

def foundry_iq_retrieve(query: str):
    kb = load_kb()
    query = query.lower().strip()

    best_answer = None
    best_score = 0

    for item in kb:
        question = item["question"].lower()
        answer = item["answer"]

        score = 0
        for word in query.split():
            if word in question:
                score += 1

        if score > best_score:
            best_score = score
            best_answer = answer

    if best_answer and best_score > 0:
        return best_answer

    return None

def get_grounded_context(query: str):
    result = foundry_iq_retrieve(query)

    if result:
        return result
    else:
        return "No relevant information found in knowledge base."