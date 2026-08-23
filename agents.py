from crewai import Agent, LLM
from crewai_tools import SerperDevTool

llm = LLM(
    model="gpt-4o-mini",
    temperature=0.7
)

search_tool = SerperDevTool()


def create_researcher():
    return Agent(
        role="Trending Topic Researcher",
        goal=(
            "Research the latest and most relevant information about "
            "the user's topic and identify current trends."
        ),
        backstory=(
            "You are an expert internet researcher who identifies "
            "current trends, important developments, and useful facts "
            "that can make blog content relevant and timely."
        ),
        tools=[search_tool],
        llm=llm,
        verbose=True
    )


def create_writer():
    return Agent(
        role="Blog Writer",
        goal=(
            "Create a clear, engaging five-sentence article based "
            "strictly on the research provided."
        ),
        backstory=(
            "You are a professional content writer who can turn "
            "research findings into concise and engaging articles."
        ),
        llm=llm,
        verbose=True
    )


def create_seo_specialist():
    return Agent(
        role="SEO Specialist",
        goal=(
            "Optimize the article to improve its potential reach, "
            "search visibility, and reader engagement."
        ),
        backstory=(
            "You are an SEO specialist experienced in keyword research, "
            "search-friendly titles, metadata, and content optimization."
        ),
        llm=llm,
        verbose=True
    )