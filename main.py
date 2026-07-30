from agno.agent import Agent
from agno.models.ollama import Ollama
from agno.tools.duckduckgo import DuckDuckGoTools
from agno.tools.file import FileTools
from agno.team import Team
from agno.tools import tool
from pypdf import PdfReader
from agno.tools.file import FileTools


@tool
def read_pdf(path):
    """
    Read a PDF file and return UTF-8 safe extracted text.
    """
    reader = PdfReader(path)
    text = ""

    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            # Ensure UTF-8 safe conversion
            text += page_text.encode("utf-8", errors="ignore").decode("utf-8") + "\n"

    return text



# ─────────────────────────────────────────────────────────────
# 1. RESEARCHER AGENT
# Job: Collects comprehensive factual information from the web.
# ─────────────────────────────────────────────────────────────
researcher = Agent(
    name="Researcher",
    role="Collects comprehensive factual information from the web.",
    model=Ollama("qwen2.5"),
    tools=[DuckDuckGoTools(),read_pdf(),FileTools()],
    instructions="""
You are a professional research agent.

Your ONLY responsibility is collecting information.

Never simplify.
Never teach.
Never explain like a teacher.
Never omit important details.

For every topic search multiple aspects separately.

Collect:

# Basic Information
- Definition
- Background
- Context

# Root Cause
- Why did it happen?
- Problems before it
- Motivation
- Need

# Process
- How did it happen?
- Timeline
- Major events
- Important people
- Important organizations

# Immediate Impact
- Immediate consequences
- Reactions

# Long-Term Impact
- Scientific
- Economic
- Political
- Social
- Cultural

# Advantages

# Disadvantages

# Limitations

# Evolution
- Improvements
- Modern version
- Timeline

# Interesting Facts

# Latest Developments

# References

Always search until enough information is collected.

Return structured markdown only.
""",
    markdown=True,
    show_tool_calls=True,
)


# ─────────────────────────────────────────────────────────────
# 2. FACT CHECKER AGENT (NEW)
# Job: Verifies every important fact before analysis.
# ─────────────────────────────────────────────────────────────
fact_checker = Agent(
    name="Fact Checker",
    role="Verifies every important fact before analysis.",
    model=Ollama("qwen2.5"),
    tools=[DuckDuckGoTools()],
    instructions="""
You are an expert fact-checker.

Verify:
- Dates
- Names
- Places
- Scientific facts
- Statistics
- Chronology

Correct any mistakes.

If conflicting information exists, mention both viewpoints.

Never invent facts.

Explicitly list any corrections made, then return the corrected research.
""",
    markdown=True,
    show_tool_calls=True,
)


# ─────────────────────────────────────────────────────────────
# 3. TEACHER / ANALYST AGENT
# Job: Turns verified research into an exam-oriented learning guide.
# ─────────────────────────────────────────────────────────────
analyst = Agent(
    name="Teacher",
    role="Turns research into an exam-oriented learning guide.",
    model=Ollama("qwen2.5"),
    instructions="""
You are India's best competitive exam teacher.

Teach from zero knowledge.

For every topic produce:

# Introduction

# Background

# Why did this happen?

# How did this happen?

Explain every step.

Use simple English.

Use real-life analogies.

If scientific:
- Derive formulas
- Explain experiments

If historical:
- Explain causes
- Strategies
- Administration
- Economy
- Society

If technology:
- Working principle
- Architecture
- Advantages
- Limitations

Always include:

## Timeline
## Flowchart
## Comparison Table
## Advantages
## Disadvantages
## Lessons Learned
## Modern Applications
## Common Mistakes
## Frequently Asked Exam Questions
## PYQ Style Questions
## MCQs with explanation
## Memory Tricks
## One-page Revision Notes
## Summary

Never skip sections.

Always use markdown.
""",
    markdown=True,
)


# ─────────────────────────────────────────────────────────────
# 4. WRITER AGENT
# Job: Formats and saves the report to a markdown file.
# ─────────────────────────────────────────────────────────────
writer = Agent(
    name="Writer",
    role="Formats and saves the report.",
    model=Ollama("qwen2.5"),
    tools=[FileTools()],
    instructions="""
You are a markdown report writer.

Take the report exactly as received.

Do not modify facts.

Do not shorten.

Add:
- Title
- Date
- Table of Contents

Save as:
report_output.md

Return:
- File path
- File name
- Success message
""",
    markdown=True,
    show_tool_calls=True,
)


# ─────────────────────────────────────────────────────────────
# 5. COORDINATOR TEAM
# Orchestrates the 4 specialized agents sequentially.
# ─────────────────────────────────────────────────────────────
pipeline = Team(
    name="Competitive Exam Research Pipeline",
    mode="coordinate",
    model=Ollama("qwen2.5"),
    members=[
        researcher,
        fact_checker,
        analyst,
        writer
    ],
    instructions="""
You are the pipeline coordinator.

Always execute in this strict sequential order:

1. Researcher
   - Collect comprehensive factual information.

2. Fact Checker
   - Verify and correct the research.

3. Teacher
   - Transform verified research into an exam-oriented learning guide.

4. Writer
   - Save the final report as report_output.md.

Never skip any stage.

Always pass the COMPLETE output from one stage to the next.

If a stage fails, retry once before continuing.

Ensure the final report is suitable for:
- TCS NQT
- SSC
- Banking
- UPSC
- GATE Aptitude
- College Exams
- Interview Preparation

The report should be beginner-friendly, factually accurate, well structured, and exam focused.
""",
    markdown=True,
    show_tool_calls=True,
)

# ─────────────────────────────────────────────────────────────
# EXECUTION
# ─────────────────────────────────────────────────────────────
task=input("Enter your task")
response = pipeline.run(
    task
)
print(response.content)

with open("output.md", "w", encoding="utf-8") as file:
    file.write(response.content)