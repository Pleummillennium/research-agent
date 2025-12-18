# Research Agent

Multi-Agent Research Pipeline using Ollama LLM. This project demonstrates how to build a simple multi-agent system where each agent has a specific role in the research process.

## Architecture

```
User Input (Topic)
       │
       ▼
┌─────────────────┐
│  Search Agent   │  → Define scope, sub-topics, keywords
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Analyze Agent   │  → Deep analysis, insights, use cases
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Summarize Agent │  → Write structured report
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Critic Agent   │  → Review, improve, finalize
└────────┬────────┘
         │
         ▼
   Final Report
```

## Prerequisites

- Python 3.10+
- [Ollama](https://ollama.ai) installed and running

## Installation

1. Clone the repository:
```bash
git clone https://github.com/YOUR_USERNAME/research-agent.git
cd research-agent
```

2. Install Ollama (if not already installed):
```bash
# macOS
brew install ollama

# Or download from https://ollama.ai
```

3. Pull the required model:
```bash
ollama pull qwen2.5:3b
```

## Usage

Run the research pipeline:

```bash
python main.py
```

Enter your research topic when prompted, and the agents will:
1. Plan the research scope
2. Analyze the topic deeply
3. Generate a structured report
4. Review and improve the final output

## Project Structure

```
research-agent/
├── main.py              # Main entry point
├── agents/
│   ├── ollama_client.py # LLM client wrapper
│   ├── search_agent.py  # Research planning agent
│   ├── analyze_agent.py # Analysis agent
│   ├── summarize_agent.py # Report writing agent
│   └── critic_agent.py  # Review & improvement agent
└── README.md
```

## Customization

### Change LLM Model

Edit `agents/ollama_client.py`:

```python
MODEL = "qwen2.5:3b"  # Change to any Ollama model
```

Popular alternatives:
- `llama3.2:3b` - Meta's Llama
- `mistral:7b` - Mistral AI
- `gemma2:9b` - Google Gemma

## License

MIT
