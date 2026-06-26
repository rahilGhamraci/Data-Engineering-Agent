# 🤖 Data Engineering Agent

An AI-powered multi-agent system that assists data engineers in designing production-ready data pipelines from natural language requirements.

The application follows an **agentic architecture**, where specialized AI agents collaborate to transform a business requirement into a complete data engineering solution, including:

* Data Model
* ETL Pipeline Design
* PySpark Skeleton
* Data Quality Review
* Technical Documentation

---

# Features

* 💬 ChatGPT-like conversational interface
* 🤖 Multi-agent orchestration
* ❓ Automatic requirement clarification
* 🗂️ Relational data model generation
* 🔄 ETL pipeline design
* ⚡ Production-ready PySpark skeleton generation
* ✅ Data quality review
* 📄 Documentation generation
* 📦 Structured JSON outputs between agents

---

# Architecture

```text
                 User
                  │
                  ▼
          Clarifier Agent
                  │
                  ▼
         Data Modeler Agent
                  │
                  ▼
        ETL Designer Agent
                  │
                  ▼
      PySpark Generator Agent
                  │
                  ▼
     Quality Reviewer Agent
                  │
                  ▼
       Documentation Agent
                  │
                  ▼
              Frontend
```

Each agent has a single responsibility and communicates through a shared `PipelineState` object.

---

# Project Structure

```text
data-engineering-agent/

│
├── agents/
│   ├── clarifier.py
│   ├── modeler.py
│   ├── etl_designer.py
│   ├── pyspark_generator.py
│   ├── quality_reviewer.py
│   ├── documenter.py
│   └── orchestrator.py
│
├── prompts/
│
├── models/
│
├── services/
│
├── utils/
│
├── static/
│
├── templates/
│
├── app.py
│
└── README.md
```

---

# Workflow

1. User describes the desired data pipeline.
2. Clarifier Agent asks follow-up questions.
3. User answers the clarification questions.
4. The orchestration pipeline executes:

   * Data Modeler
   * ETL Designer
   * PySpark Generator
   * Quality Reviewer
   * Documentation Generator
5. Results are displayed in the web interface.

---

# Tech Stack

Backend

* Python
* Flask
* Groq API
* Llama 3.3 70B

Frontend

* HTML
* CSS
* JavaScript

Architecture

* Multi-Agent Design Pattern
* Shared Pipeline State
* Prompt Engineering
* JSON-based Agent Communication

---

# Running the Project

## Clone the repository

```bash
git clone <repository-url>
cd data-engineering-agent
```

## Install dependencies

```bash
pip install -r requirements.txt
```

## Create a `.env` file

```text
GROQ_API_KEY=your_api_key_here
```

## Run

```bash
python app.py
```

The application will be available at:

```
http://127.0.0.1:5000
```

---

# Future Improvements

* LangGraph orchestration
* Streaming responses
* Real-time execution progress
* PDF documentation export
* SQL generation
* Airflow DAG generation
* Mermaid ER diagrams
* Docker support
* Unit and integration tests
* Conversation history
* Authentication

---

# Learning Objectives

This project was built to strengthen practical skills in:

* Agentic AI
* Prompt Engineering
* AI Orchestration
* Flask
* LLM Integration
* Software Architecture
* Modular Python Design
* Frontend/Backend Integration
* JSON-based AI communication


