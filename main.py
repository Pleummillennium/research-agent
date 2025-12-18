from agents.search_agent import search_agent
from agents.analyze_agent import analyze_agent
from agents.summarize_agent import summarize_agent
from agents.critic_agent import critic_agent

def run_research(topic: str):
    print("🔍 Step 1: Searching...\n")
    search_result = search_agent(topic)

    print("🧠 Step 2: Analyzing...\n")
    analysis = analyze_agent(topic, search_result)

    print("📝 Step 3: Summarizing...\n")
    draft_report = summarize_agent(topic, analysis)

    print("🧐 Step 4: Critic Reviewing...\n")
    final_report = critic_agent(topic, draft_report)

    return final_report


if __name__ == "__main__":
    topic = input("🔎 Enter research topic: ")
    print("\n⏳ Running full research pipeline...\n")
    result = run_research(topic)
    print("\n📄 FINAL RESULT:\n")
    print(result)