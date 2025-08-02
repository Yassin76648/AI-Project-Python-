# backend.py
import json

def load_knowledge_base(path="career_knowledge.json"):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        print("Knowledge base file not found.")
        return {}
