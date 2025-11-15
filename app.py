import streamlit as st
from PIL import Image, ImageDraw, ImageFont
import pandas as pd
import altair as alt
import numpy as np
import io

st.set_page_config(page_title="Autobiography & Portfolio", layout="wide", initial_sidebar_state="expanded")

# Custom Styles
st.markdown(
    """
    <style>
    [data-testid="stSidebar"] {
        background-color: #1e2230;
        padding: 25px 20px;
    }

    .project-card {
        background: #1f1f29;
        padding: 24px;
        border-radius: 14px;
        margin-bottom: 25px;
        border: 1px solid #2c2f3c;
    }
    .project-title {
        font-size: 22px;
        font-weight: 700;
        margin-bottom: -5px;
    }
    .project-year {
        font-size: 14px;
        opacity: 0.7;
        margin-bottom: 12px;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# Sidebar
with st.sidebar:
    st.header("Navigation")
    st.markdown("""
    <style>
    .sidebar-link {
        display: block;
        padding: 12px;
        text-align: center;
        background-color: #495B68 !important;
        color: white !important;
        font-weight: 600;
        font-size: 17px;
        border-radius: 8px;
        text-decoration: none !important;
        margin-bottom: 10px;
        transition: background-color 0.3s;
    }
    .sidebar-link:hover {
        background-color: #5081A4 !important;
    }
    </style>
    """, unsafe_allow_html=True)

    st.sidebar.markdown("""
    <div style="display: flex; flex-direction: column; gap: 12px; margin-top: 10px;">
        <a class="sidebar-link" href="#about-me">About Me</a>
        <a class="sidebar-link" href="#contact">Contact</a>
        <a class="sidebar-link" href="#source-code">Source Code</a>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    st.header("Ask Me Anything!")

    with st.form("ask_form"):
        name = st.text_input("Name")
        email = st.text_input("Email")
        msg = st.text_area("Message")
        send = st.form_submit_button("SEND")
        if send:
            st.success("Your message has been sent!")

    st.markdown("---")
    st.header("Resume")
    st.download_button("Download Resume", "Sample Resume".encode(), "resume.txt")


# Header
st.markdown('<div id="about-me"></div>', unsafe_allow_html=True)
col1, col2 = st.columns([1,3])
with col1:
    st.image("media/profile_pic.png", use_container_width=True)


with col2:
    st.title("Mary Avriel Rainne M. Borromeo")
    st.subheader("Computer Science Student")
    st.write("Doing my best just to get by, I navigate life with curiosity, determination, and a touch of humor. As I often remind myself: “For always there will be greater and lesser persons than yourself.” With this perspective, I strive to focus on growth, embrace challenges, and celebrate small victories along the way.")

    c1, c2 = st.columns(2)
    with c1:
        st.metric("Years Coding", "3", "+1")
    with c2:
        st.metric("Projects", "4", "+1")

st.markdown("---")

# Tabs
tabs = st.tabs(["About Me", "Portfolio", "Others"])

with tabs[0]:
    st.header("About Me")
    st.subheader("Autobiography")
    st.write("""
    It all started during high school, a time when I had little direction regarding my future career. I often referred to myself as a “jack of all trades, master of none,” finding it difficult to pick a single area of expertise. However, everything changed in 10th grade when we had a computer programming class. While many of my classmates groaned at the thought of coding, I found myself genuinely intrigued. The logic, the creativity, and the problem-solving aspects of programming immediately resonated with me. I rediscovered my love for technology and games, and realized that this was the path I wanted to pursue.

    Since then, I have immersed myself in the world of computer science, constantly learning, experimenting, and building. What began as a high school curiosity has now grown into a passion that continues to shape my academic and professional journey.
    """)

    st.subheader("Skills")
    st.write("""
    • **Languages & Frameworks**: C, C++, Java, Python, SQL, Kotlin, Spring Boot

    • **Soft Skills**: Creativity, Problem Solving, Adaptability, Critical Thinking, Resilience under Pressure
    """)

    st.subheader("Education")
    st.write("""
    • Cebu Institute of Technology - University (**BS Computer Science**)
    
    • Cebu City National Science High School
    """)

with tabs[1]:
    st.header("Portfolio")

    # Example Project Data
    projects = [
        {
            "title": "The Adventures of Joe and Marie",
            "year": "2025",
            "desc": "A fun and challenging platformer game where two characters work together to explore tricky levels. Inspired by Bread and Fred, players are tied together and must jump, swing, and climb as a team.",
            "images": ["proj1_1.png", "proj1_2.png", "proj1_3.png"],
            "stack": "Java, JavaFX, FXGL, JDBC with MySQL Connector, JDBC Connection Pool with HikariCP",
            "repo": "https://github.com/Smoll05/hardstack-capstone"
        },

        {
            "title": "SleepSync",
            "year": "2025",
            "desc": "Allows users to manually track their sleep and record dreams. It aims to promote healthy sleep habits while offering a simple way to reflect on dream experiences.",
            "images": ["proj2.png"],
            "stack": "Kotlin, Room Database, Android Architecture Components, Android Studio",
            "repo": "https://github.com/BreakfasteMeat/SleepSync"
        },

        {
            "title": "UnbeatableTD",
            "year": "2024",
            "desc": "A tower defense game where towers are Elementals. The main premise of UnbeatableTD is in its fusion mechanic wherein any two basic elements can fuse to form an evolved Elemental.",
            "images": ["proj3_1.png", "proj3_2.png", "proj3_3.png"],
            "stack": "Java",
            "repo": "https://github.com/vonandriedelapena/UnbeatableTD"
        },

        {
            "title": "WildEats",
            "year": "2025",
            "desc": "Mobile food ordering system prototype",
            "images": ["proj4.png"],
            "stack": "Figma Prototype",
            "repo": "https://www.figma.com/proto/hS89mxMWipjh6FKDbSVAdq/Wireframe?node-id=276-39&starting-point-node-id=276%3A36&t=RMHBG2cRVqGTEOi2-1"
        }
    ]

    project_path = "media/"

    for p in projects:
        st.markdown(f"<div class='project-title'>{p['title']}</div>", unsafe_allow_html=True)
        st.markdown(f"<div class='project-year'>{p['year']}</div>", unsafe_allow_html=True)

        if len(p["images"]) > 1:
            img_cols = st.columns(len(p["images"]))
            for img, col in zip(p["images"], img_cols):
                col.image(project_path + img, use_container_width=True)
        else:
            st.image(project_path + p["images"][0], use_container_width=True)
        st.write(p["desc"])

        with st.expander("Tech Stack"):
            st.write(p["stack"])

        st.link_button("GitHub Repo →", p["repo"])

    st.subheader("Projects Over The Years")
    df = pd.DataFrame({"Year": [2022,2023,2024,2025], "Projects": [0,0,1,3]})
    st.line_chart(df, x="Year", y="Projects")

with tabs[2]:
    st.header("Other Achievements")
    st.subheader("Certifications")
    st.write("""
    1. **CodeChum Java Certification** – 2025  
    2. **CodeChum C Certification** – 2024
    """)

    

# Contact Form
st.markdown("---")
st.markdown('<div id="contact"></div>', unsafe_allow_html=True)
st.header("Contact Me!")
with st.form("contact_form"):
    c_name = st.text_input("Name")
    c_email = st.text_input("Email")
    c_msg = st.text_area("Message")
    st.write("Upload Files")
    img = st.file_uploader("Upload an Image", type=["png","jpg","jpeg"])
    if img:
        st.image(img)

    vid = st.file_uploader("Upload a Video", type=["mp4","mov"])
    if vid:
        st.video(vid)

    file = st.file_uploader("Upload Any File")
    if file:
        st.write("Uploaded:", file.name)
    c_sub = st.form_submit_button("Send Message")
    
    if c_sub:
        st.success("Message submitted successfully!")

# Source Code
st.markdown("---")
st.markdown('<div id="source-code"></div>', unsafe_allow_html=True)
st.header("Source Code")
with st.expander("Show source code"):
    st.code(open(__file__, "r", encoding="utf-8").read(), language="python")