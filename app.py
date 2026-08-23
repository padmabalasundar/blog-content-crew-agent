import streamlit as st
import re

from crew import run_blog_crew


# ---------------------------------------------------------
# Page configuration
# ---------------------------------------------------------

st.set_page_config(
    page_title="AI Blog Content Assistant",
    page_icon="✍️",
    layout="wide"
)


# ---------------------------------------------------------
# Custom styling
# ---------------------------------------------------------

st.markdown(
    """
    <style>

    /* Main page */
    .main {
        padding-top: 2rem;
    }

    /* Header */
    .hero {
        padding: 1.5rem 2rem;
        border-radius: 16px;
        background: linear-gradient(
            135deg,
            #eef2ff 0%,
            #f8fafc 100%
        );
        margin-bottom: 2rem;
        border: 1px solid #e2e8f0;
    }

    .hero-title {
        font-size: 2.3rem;
        font-weight: 700;
        margin-bottom: 0.3rem;
        color: #172033;
    }

    .hero-subtitle {
        font-size: 1.05rem;
        color: #64748b;
    }

    /* Result cards */
    .result-card {
        background: white;
        border: 1px solid #e2e8f0;
        border-radius: 14px;
        padding: 1.5rem;
        margin-bottom: 1.2rem;
        box-shadow: 0 3px 12px rgba(15, 23, 42, 0.05);
    }

    .section-label {
        font-size: 0.85rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.08em;
        color: #64748b;
        margin-bottom: 0.5rem;
    }

    .seo-title {
        font-size: 1.7rem;
        font-weight: 700;
        color: #111827;
        line-height: 1.35;
    }

    .article-text {
        font-size: 1.08rem;
        line-height: 1.85;
        color: #334155;
    }

    .meta-text {
        font-size: 1rem;
        line-height: 1.7;
        color: #475569;
    }

    /* Keyword badges */
    .keyword {
        display: inline-block;
        padding: 0.45rem 0.8rem;
        margin: 0.25rem;
        border-radius: 20px;
        background: #eef2ff;
        color: #4338ca;
        font-size: 0.9rem;
        font-weight: 500;
        border: 1px solid #c7d2fe;
    }

    /* Agent status */
    .agent-status {
        padding: 1rem;
        border-radius: 12px;
        background: #f8fafc;
        border: 1px solid #e2e8f0;
        margin-bottom: 1rem;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# ---------------------------------------------------------
# Header
# ---------------------------------------------------------

st.markdown(
    """
    <div class="hero">
        <div class="hero-title">✍️ AI Blog Content Assistant</div>
        <div class="hero-subtitle">
            Research trending topics, create engaging content,
            and optimize it for SEO using a CrewAI multi-agent workflow.
        </div>
    </div>
    """,
    unsafe_allow_html=True
)


# ---------------------------------------------------------
# Topic input
# ---------------------------------------------------------

topic = st.text_input(
    "🔎 What would you like to write about?",
    placeholder="Example: Electric vehicle trends in 2026",
)


# ---------------------------------------------------------
# Generate button
# ---------------------------------------------------------

if st.button(
    "✨ Generate Blog Content",
    type="primary",
    use_container_width=True
):

    if not topic.strip():

        st.warning("Please enter a topic first.")

    else:

        # -------------------------------------------------
        # Crew execution
        # -------------------------------------------------

        with st.status(
            "🤖 CrewAI agents are working...",
            expanded=True
        ) as status:

            st.write("🔎 **Researcher** — researching current trends...")
            st.write("✍️ **Writer** — creating the five-sentence article...")
            st.write("🚀 **SEO Specialist** — optimizing for search visibility...")

            try:

                result = run_blog_crew(topic)

                status.update(
                    label="✅ Blog content generated successfully!",
                    state="complete",
                    expanded=False
                )

            except Exception as e:

                status.update(
                    label="❌ Crew execution failed",
                    state="error",
                    expanded=True
                )

                st.error(str(e))
                st.stop()


        # -------------------------------------------------
        # Extract CrewAI result
        # -------------------------------------------------

        raw_result = result.raw if hasattr(result, "raw") else str(result)


        # -------------------------------------------------
        # Extract individual sections
        # -------------------------------------------------

        seo_title = ""
        article = ""
        keywords = []
        meta_description = ""


        # SEO Title
        title_match = re.search(
            r"SEO Title:\s*(.*?)(?=\n\s*Article:)",
            raw_result,
            re.DOTALL | re.IGNORECASE
        )

        if title_match:
            seo_title = title_match.group(1).strip()


        # Article
        article_match = re.search(
            r"Article:\s*(.*?)(?=\n\s*SEO Keywords:)",
            raw_result,
            re.DOTALL | re.IGNORECASE
        )

        if article_match:
            article = article_match.group(1).strip()


        # Keywords
        keywords_match = re.search(
            r"SEO Keywords:\s*(.*?)(?=\n\s*Meta Description:)",
            raw_result,
            re.DOTALL | re.IGNORECASE
        )

        if keywords_match:

            keyword_text = keywords_match.group(1).strip()

            keywords = re.split(
                r"\n|,",
                keyword_text
            )

            keywords = [
                re.sub(r"^\s*\d+[\.\)]\s*", "", k).strip()
                for k in keywords
                if k.strip()
            ]


        # Meta description
        meta_match = re.search(
            r"Meta Description:\s*(.*)",
            raw_result,
            re.DOTALL | re.IGNORECASE
        )

        if meta_match:
            meta_description = meta_match.group(1).strip()


        # -------------------------------------------------
        # Display results
        # -------------------------------------------------

        st.markdown("## 📝 Your Blog Content")

        # SEO Title
        if seo_title:

            st.markdown(
                f"""
                <div class="result-card">

                    <div class="section-label">
                        🎯 SEO-Friendly Title
                    </div>

                    <div class="seo-title">
                        {seo_title}
                    </div>

                </div>
                """,
                unsafe_allow_html=True
            )


        # Article
        if article:

            st.markdown(
                f"""
                <div class="result-card">

                    <div class="section-label">
                        📝 Article
                    </div>

                    <div class="article-text">
                        {article}
                    </div>

                </div>
                """,
                unsafe_allow_html=True
            )


        # Keywords
        if keywords:

            keyword_html = ""

            for keyword in keywords:

                keyword_html += (
                    f'<span class="keyword">{keyword}</span>'
                )

            st.markdown(
                f"""
                <div class="result-card">

                    <div class="section-label">
                        🔑 SEO Keywords
                    </div>

                    <div>
                        {keyword_html}
                    </div>

                </div>
                """,
                unsafe_allow_html=True
            )


        # Meta description
        if meta_description:

            st.markdown(
                f"""
                <div class="result-card">

                    <div class="section-label">
                        📄 Meta Description
                    </div>

                    <div class="meta-text">
                        {meta_description}
                    </div>

                </div>
                """,
                unsafe_allow_html=True
            )


        # -------------------------------------------------
        # Fallback
        # -------------------------------------------------

        if not seo_title and not article:

            st.warning(
                "The result format was different from expected. "
                "Here is the raw CrewAI output:"
            )

            st.write(raw_result)