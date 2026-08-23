from crewai import Task


def create_research_task(agent, topic):

    return Task(
        description=f"""
            Research the CURRENT and LATEST trends related to this blog topic:

            {topic}

            Focus primarily on information from 2026 and the most recent
            available sources.

            Find:
            - Current 2026 trends
            - Recent developments
            - Recent statistics
            - New technologies or announcements
            - Current market or industry changes
            - Topics currently attracting attention

            Do not present old information as a current trend.
            Clearly distinguish historical context from current developments.

            Provide a concise research summary for the writer.
            """,
        expected_output=(
            "A concise research summary containing current trends, "
            "important facts, and relevant insights."
        ),
        agent=agent
    )


def create_writing_task(agent, research_task):

    return Task(
        description="""
        Using the research provided by the researcher, write a
        concise article about the topic.

        Requirements:
        - Exactly 5 sentences
        - Clear and engaging language
        - Suitable for a general audience
        - Use only information supported by the research
        - Avoid unnecessary introduction or conclusion
        """,
        expected_output=(
            "A polished article containing exactly five sentences."
        ),
        agent=agent,
        context=[research_task]
    )


def create_seo_task(agent, writing_task):

    return Task(
        description="""
        Optimize the article produced by the writer for SEO.

        Provide:
        1. An SEO-friendly title
        2. The final five-sentence article
        3. 5-10 relevant SEO keywords
        4. A short meta description

        Preserve the article's meaning and keep the article itself
        to exactly five sentences.
        """,
        expected_output="""
        SEO Title:
        ...

        Article:
        ...

        SEO Keywords:
        ...

        Meta Description:
        ...
        """,
        agent=agent,
        context=[writing_task]
    )