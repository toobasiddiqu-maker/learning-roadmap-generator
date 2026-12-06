import streamlit as st
from groq import Groq

st.set_page_config(page_title="AI Learning Roadmap Generator")
st.title("AI-Powered Learning Roadmap Generator")
st.write("Enter your learning preferences and let AI create a step-by-step roadmap for you.")

skill = st.text_input("Skill Name", placeholder="e.g. Python, English Speaking, Web Development")
level = st.selectbox("Current Knowledge Level", ["Beginner", "Intermediate", "Have Good Knowledge"])
duration = st.selectbox("Learning Duration", ["1 month", "2 months", "3 months", "6 months"])
daily_hours = st.selectbox("Daily Study Hours", ["1 hour", "2 hours", "3 hours", "4 hours"])

if "roadmap" not in st.session_state:
    st.session_state.roadmap = ""

def generate_roadmap(skill, level, duration, daily_hours):
    client = Groq(api_key=st.secrets["GROQ_API_KEY"])
    prompt = f"""
    You are an expert teacher and learning coach.
    Create a personalized learning roadmap for a student.

    Skill to learn: {skill}
    Current level: {level}
    Total duration: {duration}
    Daily study time: {daily_hours}

    Give the roadmap in this format:
    1. Learning Overview - what they will achieve
    2. Week-by-week plan - what to learn each week
    3. Daily routine based on their daily study time
    4. Practice tasks and small projects
    5. Tips to stay consistent

    Keep it simple, practical and encouraging.
    """
    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content

if st.button("Generate My Roadmap"):
    if skill.strip() == "":
        st.warning("Please enter a skill name first.")
    else:
        with st.spinner("Creating your roadmap..."):
            st.session_state.roadmap = generate_roadmap(skill, level, duration, daily_hours)

if st.session_state.roadmap:
    st.markdown(st.session_state.roadmap)
    st.download_button(
        label="Download My Roadmap",
        data=st.session_state.roadmap,
        file_name="my-learning-roadmap.txt",
        mime="text/plain"
    )
