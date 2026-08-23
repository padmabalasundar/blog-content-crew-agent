import streamlit as st
from crew import run_blog_crew

st.set_page_config(
    page_title="AI Blog Content Assistant",
    page_icon="✍️",
    layout="wide"
)

st.title("✍️ AI Blog Content Assistant")
st.write(
    "Enter a topic and let three CrewAI agents research, write, "
    "and optimize your blog content."
)

topic = st.text_input(
    "Enter your blog topic",
    placeholder="Example: Generative AI trends in 2026"
)

if st.button("Generate Blog Content", type="primary"):

    if not topic.strip():
        st.warning("Please enter a topic.")
    else:
        with st.spinner(
            "CrewAI agents are working... Researching → Writing → SEO optimization"
        ):
            try:
                result = run_blog_crew(topic)

                st.success("Blog content generated successfully!")

                st.subheader("📝 Final Blog Content")
                st.write(result)

            except Exception as e:
                st.error(f"Something went wrong: {e}")