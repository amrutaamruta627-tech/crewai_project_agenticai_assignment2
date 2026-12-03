from crewai import Crew, Process

from agents import researcher, writer, reviewer
from tasks import research_task, writing_task, review_task


def run_research(topic, progress_callback=None):

    # Create a fresh crew for each research request
    research_crew = Crew(
        agents=[
            researcher,
            writer,
            reviewer
        ],

        tasks=[
            research_task,
            writing_task,
            review_task
        ],

        process=Process.sequential,
        verbose=False,
        task_callback=progress_callback
    )

    # Execute the agents sequentially
    result = research_crew.kickoff(
        inputs={"topic": topic}
    )

    return result