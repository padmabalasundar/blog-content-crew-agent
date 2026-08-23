from crewai import Crew, Process

from agents import (
    create_researcher,
    create_writer,
    create_seo_specialist
)

from tasks import (
    create_research_task,
    create_writing_task,
    create_seo_task
)


def run_blog_crew(topic):

    researcher = create_researcher()
    writer = create_writer()
    seo_specialist = create_seo_specialist()

    research_task = create_research_task(
        researcher,
        topic
    )

    writing_task = create_writing_task(
        writer,
        research_task
    )

    seo_task = create_seo_task(
        seo_specialist,
        writing_task
    )

    crew = Crew(
        agents=[
            researcher,
            writer,
            seo_specialist
        ],
        tasks=[
            research_task,
            writing_task,
            seo_task
        ],
        process=Process.sequential,
        verbose=True
    )

    result = crew.kickoff()

    return result