from crewai import Task
from agents import researcher, writer, reviewer


# TASK 1: RESEARCHER
research_task = Task(
    description=(
        "/no_think "
        "Research the topic: {topic}. "
        "Prepare a concise evidence brief containing "
        "key findings, benefits, challenges and examples. "
        "Include reliable sources only when identifiable. "
        "Never invent statistics, quotations or references. "
        "Clearly mark claims that cannot be verified."
    ),
    expected_output=(
        "A concise research brief with key findings, "
        "benefits, challenges, examples and available sources."
    ),
    agent=researcher
)


# TASK 2: WRITER
writing_task = Task(
    description=(
        "/no_think "
        "Using the research brief, write a professional report "
        "on {topic}. Include a title, introduction, key findings, "
        "benefits, challenges and conclusion. "
        "Use clear language and avoid repetition. "
        "Do not add unsupported facts. "
        "Keep the report approximately 600-800 words."
    ),
    expected_output=(
        "A well-structured Markdown research report "
        "of approximately 600-800 words."
    ),
    agent=writer,
    context=[research_task]
)


# TASK 3: REVIEWER
review_task = Task(
    description=(
        "/no_think "
        "Review both the original research brief and the written "
        "report on {topic}. "
        "Check factual consistency, clarity, grammar and structure. "
        "Remove repetition and flag unsupported claims. "
        "Do not rewrite the entire report unnecessarily. "
        "Return the corrected final report in Markdown. "
        "Keep the final report under 800 words."
    ),
    expected_output=(
        "A corrected, concise Markdown research report "
        "with unsupported claims removed or clearly qualified."
    ),
    agent=reviewer,
    context=[research_task, writing_task]
)