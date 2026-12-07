import streamlit as st
from groq import Groq
from fpdf import FPDF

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
    Use simple plain text only. Do not use tables, emojis or special symbols.
    """
    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content

def make_pdf(text):
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=20)
    pdf.add_page()
    pdf.set_fill_color(15, 118, 110)
    pdf.set_text_color(255, 255, 255)
    pdf.set_font("helvetica", "B", 16)
    pdf.cell(0, 14, "My Learning Roadmap", new_x="LMARGIN", new_y="NEXT", fill=True, align="C")
    pdf.ln(6)
    pdf.set_text_color(40, 40, 40)
    pdf.set_font("helvetica", size=11)
    clean = text.replace("**", "").replace("#", "").replace("|", " ")
    clean = clean.replace("\u2014", "-").replace("\u2013", "-")
    clean = clean.encode("latin-1", "ignore").decode("latin-1")
    pdf.multi_cell(0, 7, clean)
    return bytes(pdf.output())

if st.button("Generate My Roadmap"):
    if skill.strip() == "":
        st.warning("Please enter a skill name first.")
    else:
        with st.spinner("Creating your roadmap..."):
            st.session_state.roadmap = generate_roadmap(skill, level, duration, daily_hours)

if st.session_state.roadmap:
    st.markdown(st.session_state.roadmap)
    st.download_button(
        label="Download My Roadmap (PDF)",
        data=make_pdf(st.session_state.roadmap),
        file_name="my-learning-roadmap.pdf",
        mime="application/pdf"
    )
