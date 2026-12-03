from crewai import Agent, LLM

# -----------------------------------
# LOCAL OLLAMA MODEL
# -----------------------------------

llm = LLM(
    model="ollama/qwen3:1.7b",
    base_url="http://localhost:11434",
    temperature=0.2,
    max_tokens=1200
)

# -----------------------------------
# AGENT 1: RESEARCHER
# -----------------------------------

researcher = Agent(
    role="Research Analyst",

    goal=(
        "Research {topic} and prepare concise, "
        "relevant and evidence-based findings."
    ),

    backstory=(
        "/no_think "
        "You are a focused research analyst. "
        "Identify important facts, benefits, challenges "
        "and relevant examples. Avoid repetition and "
        "clearly identify uncertain information."
    ),

    llm=llm,
    verbose=False,
    allow_delegation=False,
    max_iter=2
)

# -----------------------------------
# AGENT 2: WRITER
# -----------------------------------

writer = Agent(
    role="Professional Report Writer",

    goal=(
        "Create a clear and professional report "
        "using the research findings."
    ),

    backstory=(
        "You write structured academic reports. "
        "Include an introduction, key findings, "
        "benefits, challenges and conclusion. "
        "Do not introduce unsupported facts."
    ),

    llm=llm,
    verbose=False,
    allow_delegation=False,
    max_iter=2
)

# -----------------------------------
# AGENT 3: REVIEWER
# -----------------------------------

reviewer = Agent(
    role="Quality Reviewer",

    goal=(
        "Review and improve the final report "
        "for accuracy, clarity and completeness."
    ),

    backstory=(
        "You are a strict academic reviewer. "
        "Remove repetition, correct inconsistencies "
        "and preserve important findings. "
        "Return the complete refined report."
    ),

    llm=llm,
    verbose=False,
    allow_delegation=False,
    max_iter=2
)