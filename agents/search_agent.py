from agents.ollama_client import call_llm

def search_agent(topic: str) -> str:
    prompt = f"""
You are a research planning agent.

Given the topic: "{topic}"

1. Define the scope of research
2. List key sub-topics
3. List important keywords

Return in clear bullet points.
"""
    return call_llm(prompt)