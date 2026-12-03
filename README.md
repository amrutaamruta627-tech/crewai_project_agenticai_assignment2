🤖 CrewAI Multi-Agent Research Assistant

An intelligent research and report generation application powered by CrewAI, Python, Ollama, and Streamlit.

📌 Project Overview

This project automates research report generation using three specialized AI agents working together in a sequential workflow.

🤖 AI Agents

1. Researcher Agent: Analyzes the given topic and prepares a research brief containing key findings, benefits, challenges, and examples.
2. Writer Agent: Converts the research findings into a structured and professional report.
3. Reviewer Agent: Reviews the report for clarity, grammar, consistency, and unsupported claims before producing the final version.

⚙️ Technologies Used

- Python
- CrewAI
- Ollama
- Qwen3:1.7B
- Streamlit

🔄 Workflow

User Input → Researcher → Writer → Reviewer → Final Report

The agents execute sequentially, with each agent using the required output from the previous tasks.

✨ Key Features

- Multi-agent AI collaboration.
- Sequential task execution.
- Local LLM integration using Ollama.
- Interactive Streamlit web interface.
- Automated research report generation.
- Final report displayed in Markdown format.
- Downloadable research reports.
- Basic input validation and error handling.

🚀 How to Run

1. Install Python and Ollama.

2. Download the Qwen3:1.7B model using:
   
   "ollama pull qwen3:1.7b"

3. Install the required Python packages:
   
   "pip install crewai streamlit"

4. Run the application:
   
   "python -m streamlit run app.py"

5. Enter a research topic and generate your report.

📂 Project Structure

- "agents.py" – Defines the three AI agents and local LLM.
- "tasks.py" – Defines the research, writing, and review tasks.
- "crew.py" – Manages sequential agent execution.
- "app.py" – Streamlit web application.
- "final_report.md" – Generated research report.

🎯 Objective

To demonstrate multi-agent collaboration, task orchestration, and local language model integration through an automated research and report generation system.

👩‍💻 Developed Using

Python | CrewAI | Ollama | Streamlit
