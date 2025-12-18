from agents.ollama_client import call_llm

def summarize_agent(topic: str, analysis: str) -> str:
    prompt = f"""
You are a professional research writer.

Topic: {topic}

Analysis:
{analysis}

Write a well-structured research report with:
1. Overview
2. Key Insights (bullet points)
3. Pros and Cons
4. Conclusion
"""
    return call_llm(prompt)