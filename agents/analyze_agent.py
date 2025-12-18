from agents.ollama_client import call_llm

def analyze_agent(topic: str, search_result: str) -> str:
    prompt = f"""
You are an expert analyst.

Topic: {topic}

Research scope and keywords:
{search_result}

Analyze this topic deeply.
Focus on insights, real-world use cases, benefits, and challenges.
"""
    return call_llm(prompt)