from agents.ollama_client import call_llm

def critic_agent(topic: str, report: str) -> str:
    prompt = f"""
You are a strict research critic and editor.

Topic:
{topic}

Research report:
{report}

Evaluate the report based on:
1. Clarity
2. Depth of analysis
3. Logical consistency
4. Missing important points

Then:
- List weaknesses
- Suggest improvements
- Rewrite the improved final version
"""
    return call_llm(prompt)