# 🧠 AI Project Review Board using Multi-Agent LLMs

A **Multi-Agent AI System** built using **three locally running open-source Large Language Models (LLMs)** with **Ollama**.

Instead of relying on a single AI model, this project simulates an **AI Project Review Board**, where multiple AI experts collaborate to evaluate an AI project idea from different perspectives.

The project is built entirely using **Python**, **Jupyter Notebook**, and **Ollama**, with **no cloud APIs or paid services required**.

---

## 🚀 Project Overview

The AI Project Review Board consists of three specialized AI agents.

| Agent | Model | Responsibility |
|--------|--------|----------------|
| 🦙 Innovation Expert | Llama 3.2 | Evaluates creativity, uniqueness, and innovative features |
| 🧠 Technical Expert | Phi-4 Mini | Evaluates technical feasibility, architecture, and implementation |
| 💎 Research Expert | Gemma 3:4B | Evaluates research novelty, identifies research gaps, and prepares the final review |

Each agent receives the complete conversation history and contributes independently before the discussion continues.

Finally, the Research Expert prepares a structured project review report.

---

# 🏗 Project Workflow

```text
                 User Project Idea
                         │
                         ▼
              🦙 Llama 3.2 (Innovation)
                         │
                         ▼
               🧠 Phi-4 Mini (Technical)
                         │
                         ▼
             💎 Gemma 3:4B (Research)
                         │
                         ▼
                Conversation Updated
                         │
               (Repeated for N Rounds)
                         │
                         ▼
          📊 Final AI Project Review Report
```

---

# ✨ Features

- Multi-Agent AI collaboration
- 100% Local LLM inference
- Powered by Ollama
- Uses three open-source models
- Prompt Engineering
- Conversation Memory
- AI Consensus Generation
- Structured Project Review Report
- Completely Offline
- No API Keys Required
- No Internet Required (after downloading models)

---

# 🤖 Models Used

| Model | Role |
|---------|------|
| Llama 3.2 | Innovation Expert |
| Phi-4 Mini | Technical Expert |
| Gemma 3:4B | Research Expert |

All models are executed locally using **Ollama**.

---

# 📁 Project Structure

```text
AI_Project_Review_Board/

│
├── AI_Project_Review_Board.ipynb
├── project_review_report.md
├── README.md
├── pyproject.toml
├── uv.lock
├── .python-version
├── .gitignore
└── .venv/
```

---

# ⚙ Requirements

- Python 3.11+
- Ollama
- OpenAI Python SDK
- Jupyter Notebook
- uv (recommended)

---

# 📦 Installation

## 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/AI_Project_Review_Board.git

cd AI_Project_Review_Board
```

---

## 2. Install Ollama

Download Ollama from

https://ollama.com/download

Verify installation

```bash
ollama --version
```

---

## 3. Pull the Required Models

```bash
ollama pull llama3.2

ollama pull phi4-mini

ollama pull gemma3:4b
```

Verify

```bash
ollama list
```

---

## 4. Create Virtual Environment (Recommended)

Using uv

```bash
uv venv
```

Activate

### Windows

```bash
.venv\Scripts\activate
```

### Linux / macOS

```bash
source .venv/bin/activate
```

---

## 5. Install Dependencies

```bash
uv add openai

uv add jupyter

uv add ipykernel
```

or

```bash
pip install openai jupyter ipykernel
```

---

## 6. Start Ollama

Open another terminal

```bash
ollama serve
```

Leave this terminal running.

---

## 7. Launch Jupyter Notebook

```bash
jupyter notebook
```

Open

```
AI_Project_Review_Board.ipynb
```

Run all cells.

---

# 💡 Example

Input

```
AI-powered ADR Reporting System
```

Discussion

```
🦙 Innovation Expert

↓

🧠 Technical Expert

↓

💎 Research Expert

↓

Multiple Discussion Rounds
```

Output

```
Project Summary

Innovation Score

Technical Feasibility Score

Research Novelty Score

Strengths

Weaknesses

Technical Risks

Future Scope

Final Verdict
```

---

# 🛠 Technologies Used

- Python
- Jupyter Notebook
- Ollama
- OpenAI Python SDK
- Markdown
- Local LLMs

---

# 🎯 Concepts Demonstrated

- Multi-Agent AI
- Prompt Engineering
- Conversation Memory
- AI Collaboration
- LLM Orchestration
- System Prompts
- User Prompts
- OpenAI Client
- Local AI Deployment
- Consensus Generation

---

# 🔒 Privacy

This project runs entirely on your local machine.

- No cloud inference
- No external API calls
- No project data leaves your computer
- No paid API keys required

---

# 🌍 Open Source

This project uses **open-source Large Language Models** running locally with **Ollama**.

No proprietary AI services are required after downloading the models.

Supported models include:

- Llama 3.2
- Phi-4 Mini
- Gemma 3:4B

You can easily replace them with any Ollama-compatible model.

---

# 🚀 Future Improvements

- Streamlit Web Interface
- LangGraph Integration
- Persistent Conversation Memory
- PDF Report Generation
- Voice-based Project Review
- More AI Expert Roles
- Voting-based Consensus
- Web Search Integration
- RAG Support

---

# 🤝 Contributing

Contributions are welcome!

Feel free to fork this repository, improve the prompts, add new AI agents, or support additional local models.

---

# 📜 License

This project is released under the MIT License.

---

# 👨‍💻 Author

**Sailesh Chikkam**

B.Tech CSE (AI & ML)

AI Engineer | Machine Learning | LLM Engineering

GitHub: https://github.com/saileshchikkam

---

⭐ If you found this project useful, consider giving it a star!