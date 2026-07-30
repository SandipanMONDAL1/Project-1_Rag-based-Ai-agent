# 📚 Competitive Exam Research Pipeline

An AI-powered multi-agent research and teaching pipeline built using **Agno** and **Ollama**. The system automatically researches any topic, verifies the facts, converts the research into an exam-oriented learning guide, and finally exports the result as a Markdown report.

The pipeline is designed for students preparing for:

* TCS NQT
* SSC
* Banking
* UPSC
* GATE
* College Exams
* Technical Interviews

---

# Features

* 🔍 Comprehensive web research using DuckDuckGo
* ✅ Automatic fact checking
* 📖 Beginner-friendly explanations
* 📝 Exam-oriented notes
* 📅 Timeline generation
* 📊 Comparison tables
* 🌊 Flowcharts
* 💡 Memory tricks
* ❓ MCQs with explanations
* 📚 PYQ-style questions
* 📄 One-page revision notes
* 📁 Markdown report generation
* 📑 PDF document reading support

---

# Multi-Agent Architecture

```
                    User Query
                         │
                         ▼
               ┌───────────────────┐
               │   Research Agent  │
               └───────────────────┘
                         │
                         ▼
               ┌───────────────────┐
               │  Fact Checker     │
               └───────────────────┘
                         │
                         ▼
               ┌───────────────────┐
               │ Teacher / Analyst │
               └───────────────────┘
                         │
                         ▼
               ┌───────────────────┐
               │   Writer Agent    │
               └───────────────────┘
                         │
                         ▼
                  output.md
```

---

# Agent Responsibilities

## 1. Research Agent

Responsible for collecting detailed information from the internet.

It gathers:

* Definitions
* Background
* Historical context
* Causes
* Timeline
* Major events
* Organizations
* Scientific details
* Advantages
* Disadvantages
* Limitations
* Latest developments
* References

The researcher can also extract text from PDF documents using **PyPDF**.

---

## 2. Fact Checker

Verifies every important fact including:

* Dates
* Statistics
* Places
* Chronology
* Scientific facts
* Names

If conflicting information exists, it reports both viewpoints.

---

## 3. Teacher / Analyst

Transforms verified research into a complete learning guide.

The generated guide includes:

* Introduction
* Background
* Step-by-step explanation
* Flowcharts
* Timeline
* Comparison tables
* Advantages
* Disadvantages
* Lessons learned
* Modern applications
* Frequently asked questions
* MCQs
* PYQ-style questions
* Memory tricks
* Revision notes
* Summary

---

## 4. Writer

Formats the final report into Markdown.

Adds:

* Title
* Date
* Table of Contents

Finally saves the report as:

```
output.md
```

---

# Supported Inputs

The pipeline can process:

* General topics
* Technical concepts
* Historical events
* Scientific topics
* Interview questions
* Competitive exam subjects
* PDF documents

Examples:

```
Explain Kubernetes

History of World War II

Operating System

Computer Networks

Indian Constitution

Artificial Intelligence

Machine Learning

Data Structures

Cloud Computing
```

---

# Project Structure

```
.
├── main.py
├── output.md
├── requirements.txt
└── README.md
```

---

# Installation

Clone the repository.

```bash
git clone https://github.com/yourusername/competitive-exam-research-pipeline.git

cd competitive-exam-research-pipeline
```

Install dependencies.

```bash
pip install -r requirements.txt
```

---

# Install Ollama

Download Ollama from:

https://ollama.com

Pull the model:

```bash
ollama pull qwen2.5
```

Start Ollama.

---

# Required Packages

```bash
pip install agno
pip install pypdf
pip install duckduckgo-search
```

or

```bash
pip install -r requirements.txt
```

---

# Usage

Run:

```bash
python main.py
```

Example:

```
Enter your task

Explain Quantum Computing
```

or

```
Read sample.pdf and teach me the entire content.
```

---

# Output

The pipeline generates a Markdown report containing:

* Detailed research
* Verified facts
* Beginner-friendly explanations
* Exam notes
* Flowcharts
* Timeline
* MCQs
* PYQs
* Summary

The report is automatically saved as:

```
output.md
```

---

# Technologies Used

* Python
* Agno
* Ollama
* Qwen2.5
* DuckDuckGo Search
* PyPDF
* Markdown

---

# Future Improvements

* RAG with Vector Database
* Multiple PDF support
* DOCX support
* PPT support
* YouTube transcript support
* Image OCR
* Citation generation
* Web UI using Streamlit or Gradio
* REST API
* Multi-language support
* Automatic quiz generation
* Flashcard generation
* PDF export
* DOCX export

---

# License

MIT License

---

# Acknowledgements

* Agno
* Ollama
* Qwen2.5
* DuckDuckGo
* PyPDF

---

## Example Workflow

```
User asks a question
          │
          ▼
Research Agent
          │
          ▼
Fact Checker
          │
          ▼
Teacher Agent
          │
          ▼
Writer Agent
          │
          ▼
output.md
```

---

Made with ❤️ using Agno + Ollama to build an intelligent competitive exam preparation assistant.
