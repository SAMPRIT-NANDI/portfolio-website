import streamlit as st
from streamlit_option_menu import option_menu
from PIL import Image
import pandas as pd

# Page Configuration
st.set_page_config(
    page_title="Samprit Nandi - Portfolio",
    page_icon="👨‍💻",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for Modern Design
st.markdown("""
<style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=Poppins:wght@300;400;500;600;700&display=swap');
    
    /* Main Background */
    .stApp {
        background: linear-gradient(135deg, #0f0c29 0%, #302b63 50%, #24243e 100%);
        min-height: 100vh;
    }
    
    /* Global Font */
    * {
        font-family: 'Inter', sans-serif;
    }
    
    /* Title Styling */
    .main-title {
        font-size: 3.5rem !important;
        font-weight: 800 !important;
        background: linear-gradient(90deg, #00d9ff, #00ff88, #00d9ff);
        background-size: 200% auto;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        animation: linear infinite;
        shimmer 3s text-align: center;
        margin-bottom: 0.5rem;
        letter-spacing: -1px;
    }
    
    @keyframes shimmer {
        0% { background-position: 0% center; }
        100% { background-position: 200% center; }
    }
    
    /* Subtitle */
    .subtitle {
        font-size: 1.3rem;
        color: #a0a0a0;
        text-align: center;
        margin-bottom: 2rem;
        font-weight: 300;
    }
    
    /* Hero Section */
    .hero-section {
        background: rgba(255, 255, 255, 0.05);
        backdrop-filter: blur(10px);
        border-radius: 20px;
        padding: 40px;
        margin: 20px 0;
        border: 1px solid rgba(255, 255, 255, 0.1);
        text-align: center;
    }
    
    /* Profile Image */
    .profile-container {
        display: flex;
        justify-content: center;
        margin-bottom: 20px;
    }
    
    .profile-img {
        width: 180px;
        height: 180px;
        border-radius: 50%;
        border: 4px solid #00d9ff;
        box-shadow: 0 0 30px rgba(0, 217, 255, 0.4);
        animation: pulse-glow 2s ease-in-out infinite;
    }
    
    @keyframes pulse-glow {
        0%, 100% { box-shadow: 0 0 20px rgba(0, 217, 255, 0.4); }
        50% { box-shadow: 0 0 40px rgba(0, 217, 255, 0.7); }
    }
    
    /* Navigation Menu */
    .nav-container {
        background: rgba(255, 255, 255, 0.08);
        backdrop-filter: blur(10px);
        border-radius: 15px;
        padding: 15px;
        margin: 20px 0;
        border: 1px solid rgba(255, 255, 255, 0.1);
    }
    
    /* Section Headers */
    .section-header {
        font-size: 2rem !important;
        font-weight: 700 !important;
        color: #00d9ff !important;
        margin-bottom: 1.5rem !important;
        position: relative;
        padding-left: 20px;
    }
    
    .section-header::before {
        content: '';
        position: absolute;
        left: 0;
        top: 50%;
        transform: translateY(-50%);
        width: 5px;
        height: 100%;
        background: linear-gradient(180deg, #00d9ff, #00ff88);
        border-radius: 3px;
    }
    
    /* Cards */
    .glass-card {
        background: rgba(255, 255, 255, 0.08);
        backdrop-filter: blur(10px);
        border-radius: 16px;
        padding: 25px;
        margin: 15px 0;
        border: 1px solid rgba(255, 255, 255, 0.1);
        transition: all 0.3s ease;
    }
    
    .glass-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 20px 40px rgba(0, 0, 0, 0.3);
        border-color: rgba(0, 217, 255, 0.3);
    }
    
    /* Skill Tags */
    .skill-tag {
        display: inline-block;
        background: linear-gradient(135deg, #00d9ff 0%, #00ff88 100%);
        color: #0f0c29;
        padding: 8px 16px;
        border-radius: 20px;
        margin: 5px;
        font-weight: 600;
        font-size: 0.9rem;
    }
    
    /* Project Cards */
    .project-card {
        background: linear-gradient(135deg, rgba(45, 45, 80, 0.8) 0%, rgba(30, 30, 60, 0.8) 100%);
        border-radius: 16px;
        padding: 25px;
        margin: 15px 0;
        border: 1px solid rgba(255, 255, 255, 0.1);
        transition: all 0.3s ease;
    }
    
    .project-card:hover {
        transform: translateY(-8px);
        box-shadow: 0 25px 50px rgba(0, 0, 0, 0.4);
        border-color: #00d9ff;
    }
    
    .project-title {
        font-size: 1.3rem;
        font-weight: 700;
        color: #ffffff;
        margin-bottom: 10px;
    }
    
    .project-desc {
        color: #b0b0b0;
        font-size: 0.95rem;
        line-height: 1.6;
    }
    
    /* Info Items */
    .info-item {
        display: flex;
        align-items: center;
        margin: 15px 0;
        padding: 15px;
        background: rgba(255, 255, 255, 0.05);
        border-radius: 10px;
    }
    
    .info-icon {
        font-size: 1.5rem;
        margin-right: 15px;
    }
    
    /* Contact Section */
    .contact-card {
        background: linear-gradient(135deg, #00d9ff 0%, #00ff88 100%);
        border-radius: 20px;
        padding: 40px;
        text-align: center;
        margin: 20px 0;
    }
    
    .contact-title {
        font-size: 2rem;
        font-weight: 700;
        color: #0f0c29;
        margin-bottom: 15px;
    }
    
    .contact-link {
        display: inline-block;
        background: rgba(15, 12, 41, 0.9);
        color: #00d9ff;
        padding: 12px 30px;
        border-radius: 25px;
        margin: 10px;
        font-weight: 600;
        text-decoration: none;
        transition: all 0.3s ease;
    }
    
    .contact-link:hover {
        transform: scale(1.05);
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.3);
    }
    
    /* Stats */
    .stat-box {
        background: linear-gradient(135deg, rgba(0, 217, 255, 0.2) 0%, rgba(0, 255, 136, 0.2) 100%);
        border-radius: 15px;
        padding: 25px;
        text-align: center;
        border: 1px solid rgba(0, 217, 255, 0.3);
    }
    
    .stat-number {
        font-size: 2.5rem;
        font-weight: 800;
        color: #00d9ff;
    }
    
    .stat-label {
        font-size: 1rem;
        color: #a0a0a0;
        margin-top: 5px;
    }
    
    /* Divider */
    .custom-divider {
        height: 2px;
        background: linear-gradient(90deg, transparent, #00d9ff, #00ff88, #00d9ff, transparent);
        margin: 30px 0;
    }
    
    /* Text Colors */
    .white-text {
        color: #ffffff !important;
    }
    
    .gray-text {
        color: #b0b0b0 !important;
    }
    
    /* Hide default Streamlit elements */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Custom Scrollbar */
    ::-webkit-scrollbar {
        width: 8px;
    }
    ::-webkit-scrollbar-track {
        background: #1a1a2e;
    }
    ::-webkit-scrollbar-thumb {
        background: linear-gradient(180deg, #00d9ff, #00ff88);
        border-radius: 4px;
    }
</style>
""", unsafe_allow_html=True)

# ============== SIDEBAR ==============
with st.sidebar:
    st.image("samprit.jpg", width="stretch")
    st.markdown("### 👨‍💻 Samprit Nandi")
    st.markdown("---")
    
    # Contact Info in Sidebar
    st.markdown("### 📬 Contact")
    st.markdown("📧 sampritnandi2004@gmail.com")
    st.markdown("📱 +91 6296209736")
    st.markdown("📍 Kalyani, Kolkata")
    st.markdown("---")
    
    # Social Links
    st.markdown("### 🔗 Connect")
    st.markdown("[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=flat&logo=linkedin)](https://www.linkedin.com/in/samprit-nandi-39b5828b6)")
    st.markdown("[![GitHub](https://img.shields.io/badge/GitHub-333?style=flat&logo=github)](https://github.com/SAMPRIT-NANDI)")
    st.markdown("[![Gmail](https://img.shields.io/badge/Gmail-D14836?style=flat&logo=gmail)](mailto:sampritnandi2004@gmail.com)")
    st.markdown("---")
    
    # Quick Stats
    st.markdown("### 📊 Quick Stats")
    st.markdown("🎯 **2+** Internships")
    st.markdown("⭐ **3** Certifications")
    st.markdown("🏆 **2** Projects")

# ============== MAIN CONTENT ==============

# Hero Section
st.markdown("<p class='main-title'>HEY, I'M SAMPRIT NANDI</p>", unsafe_allow_html=True)
st.markdown('<p class="subtitle">  Machine Learning Enthusiast | Content Writer</p>', unsafe_allow_html=True)

# Hero Description
st.markdown("""
<div class="hero-section">
    <p style="font-size: 1.1rem; color: #d0d0d0; line-height: 1.8;">
        I'm an undergraduate student at <strong style="color: #00d9ff;">JIS College of Engineering, Kalyani</strong>, 
        currently learning <strong style="color: #00ff88;">backend development</strong> and 
        <strong style="color: #00ff88;">machine learning</strong>. I'm building my skills in Flask, Python, HTML, CSS, 
        and JavaScript for web development.
    </p>
    <p style="font-size: 1rem; color: #b0b0b0; line-height: 1.8;">
        I also have skills in content writing with a strong foundation in grammar and proofreading. 
        Currently learning and eager to grow in a professional environment.
    </p>
    <div style="margin-top: 20px;">
        <a href="#contact" class="contact-link">📬 Get In Touch</a>
        <a href="#projects" class="contact-link" style="background: transparent; border: 2px solid #00d9ff; color: #00d9ff;">💼 View Projects</a>
    </div>
</div>
""", unsafe_allow_html=True)

# Stats Row
st.markdown("###")
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.markdown("[my resume](./resume2.pdf)", unsafe_allow_html=True)
    st.markdown("""
    <div class="stat-box">
        <div class="stat-number">9.15</div>
        <div class="stat-label">CGPA</div>
    </div>
    """, unsafe_allow_html=True)
with col2:
    st.markdown("""
    <a href="https://github.com/SAMPRIT-NANDI" target="_blank" style="text-decoration: none;">
        <div class="stat-box" style="cursor: pointer;">
            <div class="stat-number">2</div>
            <div class="stat-label">Projects</div>
        </div>
    </a>
    """, unsafe_allow_html=True)
with col3:
    st.markdown("""
    <div class="stat-box">
        <div class="stat-number">3</div>
        <div class="stat-label">Certifications</div>
    </div>
    """, unsafe_allow_html=True)
with col4:
    st.markdown("""
    <div class="stat-box">
        <div class="stat-number">1</div>
        <div class="stat-label">Internship</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown('<div class="custom-divider"></div>', unsafe_allow_html=True)

# Navigation Menu
with st.container():
    selected = option_menu(
        menu_title=None,
        options=["About", "Skills", "Projects", "Experience", "Education", "Contact"],
        icons=["person", "code-slash", "folder", "briefcase", "book", "envelope"],
        orientation="horizontal",
        styles={
            "container": {"padding": "10px", "background-color": "transparent"},
            "nav-link": {
                "font-size": "16px",
                "font-weight": "600",
                "color": "#a0a0a0",
                "border-radius": "10px",
                "padding": "10px 20px",
                "transition": "all 0.3s"
            },
            "nav-link-selected": {
                "background": "linear-gradient(135deg, #00d9ff 0%, #00ff88 100%)",
                "color": "#0f0c29",
                "font-weight": "700"
            },
            "icon": {"color": "#00d9ff"}
        }
    )

# ============== ABOUT SECTION ==============
if selected == "About":
    st.markdown('<h2 class="section-header">About Me</h2>', unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 2])
    with col2:
        st.markdown("""
        <div class="glass-card">
            <h3 style="color: #00d9ff; margin-bottom: 15px;">👋 Hello! I'm Samprit Nandi</h3>
            <p style="color: #d0d0d0; line-height: 1.8;">
                I am an undergraduate student at <strong>JIS College of Engineering, Kalyani</strong>, 
                pursuing <strong>B.Tech in Computer Engineering</strong>. I'm currently learning 
                <strong>backend development</strong> and <strong>machine learning</strong>.
            </p>
            <p style="color: #d0d0d0; line-height: 1.8;">
                I'm building my skills in <strong>Flask</strong>, <strong>Python</strong>, 
                along with <strong>HTML</strong>, <strong>CSS</strong>, and <strong>JavaScript</strong> 
                for web development.
            </p>
            <p style="color: #d0d0d0; line-height: 1.8;">
                I also have skills in <strong>content writing</strong> with a strong foundation in 
                grammar and proofreading. Currently learning and eager to grow in a professional environment.
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    # What I Do
    st.markdown("### 🎯 What I Do")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class="glass-card" style="text-align: center;">
            <div style="font-size: 3rem; margin-bottom: 15px;">🔥</div>
            <h4 style="color: #00d9ff; margin-bottom: 10px;">Backend Development</h4>
            <p style="color: #a0a0a0; font-size: 0.9rem;">Building robust server-side applications with Flask & Python</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="glass-card" style="text-align: center;">
            <div style="font-size: 3rem; margin-bottom: 15px;">🤖</div>
            <h4 style="color: #00d9ff; margin-bottom: 10px;">Machine Learning</h4>
            <p style="color: #a0a0a0; font-size: 0.9rem;">Developing AI models for real-world problems</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="glass-card" style="text-align: center;">
            <div style="font-size: 3rem; margin-bottom: 15px;">✍️</div>
            <h4 style="color: #00d9ff; margin-bottom: 10px;">Content Writing</h4>
            <p style="color: #a0a0a0; font-size: 0.9rem;">Creating engaging content with proofreading expertise</p>
        </div>
        """, unsafe_allow_html=True)

# ============== SKILLS SECTION ==============
elif selected == "Skills":
    st.markdown('<h2 class="section-header">My Skills</h2>', unsafe_allow_html=True)
    
    # Programming Languages & Frameworks
    st.markdown("### 💻 Programming & Frameworks")
    col1, col2 = st.columns(2)
    with col1:
        st.markdown('<span class="skill-tag">🐍 Python</span>', unsafe_allow_html=True)
    with col2:
        st.markdown('<span class="skill-tag">🌐 Flask</span>', unsafe_allow_html=True)

    
    # Frontend
    st.markdown("### 🎨 Frontend Development")
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown('<span class="skill-tag">🌍 HTML</span>', unsafe_allow_html=True)
    with col2:
        st.markdown('<span class="skill-tag">🎨 CSS</span>', unsafe_allow_html=True)
    with col3:
        st.markdown('<span class="skill-tag">📜 JavaScript</span>', unsafe_allow_html=True)
    with col4:
        st.markdown('<span class="skill-tag">📱 Bootstrap</span>', unsafe_allow_html=True)
    
    # Technical Subjects
    st.markdown("### 📚 Technical Subjects")
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown('<span class="skill-tag">💾 DSA</span>', unsafe_allow_html=True)
    with col2:
        st.markdown('<span class="skill-tag">🖥️ algo </span>', unsafe_allow_html=True)
    with col3:
        st.markdown('<span class="skill-tag">⚙️ OS</span>', unsafe_allow_html=True)
    with col4:
        st.markdown('<span class="skill-tag">📝 TOC</span>', unsafe_allow_html=True)
    
    # Machine Learning
    st.markdown("### 🤖 Machine Learning")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown('<span class="skill-tag">📊 Scikit-learn</span>', unsafe_allow_html=True)
    with col2:
        st.markdown('<span class="skill-tag">🐼 Pandas</span>', unsafe_allow_html=True)
    with col3:
        st.markdown('<span class="skill-tag">🔢 NumPy</span>', unsafe_allow_html=True)
    
    # Writing Skills
    st.markdown("### ✍️ Writing Skills")
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown('<span class="skill-tag">📄 Web Content</span>', unsafe_allow_html=True)
    with col2:
        st.markdown('<span class="skill-tag">🔍 Proofreading</span>', unsafe_allow_html=True)
    with col3:
        st.markdown('<span class="skill-tag">📖 Grammar</span>', unsafe_allow_html=True)
    with col4:
        st.markdown('<span class="skill-tag">📚 Storytelling</span>', unsafe_allow_html=True)

# ============== PROJECTS SECTION ==============
elif selected == "Projects":
    st.markdown('<h2 class="section-header" id="projects">My Projects</h2>', unsafe_allow_html=True)
    
    # GitHub Link
    st.markdown("""
    <div style="text-align: center; margin-bottom: 20px;">
        <a href="https://github.com/SAMPRIT-NANDI" class="contact-link" style="font-size: 1.1rem;">
            🐙 View All Projects on GitHub
        </a>
    </div>
    """, unsafe_allow_html=True)
    
    # Project 1 - gen-ai-1
    st.markdown("""
    <a href="https://github.com/SAMPRIT-NANDI" target="_blank" style="text-decoration: none;">
        <div class="project-card" style="cursor: pointer;">
            <div class="project-title">🤖 gen-ai-1</div>
            <p class="project-desc">
                A Generative AI project exploring the capabilities of modern AI models. 
                This project demonstrates innovative applications of AI technology for 
                solving real-world problems.
            </p>
            <div style="margin-top: 15px;">
                <span class="skill-tag" style="font-size: 0.8rem;">Python</span>
                <span class="skill-tag" style="font-size: 0.8rem;">AI/ML</span>
                <span class="skill-tag" style="font-size: 0.8rem;">Generative AI</span>
            </div>
        </div>
    </a>
    """, unsafe_allow_html=True)
    
    # Project 2
    st.markdown("""
    <a href="https://github.com/SAMPRIT-NANDI" target="_blank" style="text-decoration: none;">
        <div class="project-card" style="cursor: pointer;">
            <div class="project-title">🌾 AI-Driven Crop Pricing Prediction Model</div>
            <p class="project-desc">
                Developed an AI-powered model to predict crop prices based on various environmental and 
                market factors. Utilized machine learning algorithms to help farmers make informed decisions 
                about when to sell their produce for maximum profit.
            </p>
            <div style="margin-top: 15px;">
                <span class="skill-tag" style="font-size: 0.8rem;">Python</span>
                <span class="skill-tag" style="font-size: 0.8rem;">Machine Learning</span>
                <span class="skill-tag" style="font-size: 0.8rem;">Scikit-learn</span>
                <span class="skill-tag" style="font-size: 0.8rem;">Data Analysis</span>
            </div>
        </div>
    </a>
    """, unsafe_allow_html=True)
    
    # Project 3
    st.markdown("""
    <a href="https://github.com/SAMPRIT-NANDI" target="_blank" style="text-decoration: none;">
        <div class="project-card" style="cursor: pointer;">
            <div class="project-title">🌿 AI-Enhanced Chemical Sensor System</div>
            <p class="project-desc">
                Created an intelligent chemical sensor system for real-time environmental monitoring. 
                The system uses AI algorithms to detect and analyze various environmental parameters, 
                providing early warnings for pollution and harmful conditions.
            </p>
            <div style="margin-top: 15px;">
                <span class="skill-tag" style="font-size: 0.8rem;">Python</span>
                <span class="skill-tag" style="font-size: 0.8rem;">AI/ML</span>
                <span class="skill-tag" style="font-size: 0.8rem;">IoT</span>
                <span class="skill-tag" style="font-size: 0.8rem;">Data Science</span>
            </div>
        </div>
    </a>
    """, unsafe_allow_html=True)

# ============== EXPERIENCE SECTION ==============
elif selected == "Experience":
    st.markdown('<h2 class="section-header">Work Experience</h2>', unsafe_allow_html=True)

   
    
    # Internship
    st.markdown("""
    <div class="glass-card">
        <h4 style="color: #00d9ff; margin-bottom: 5px;">✍️ Content Writing Intern</h4>
        <p style="color: #00ff88; margin-bottom: 10px;">EARTH5r | November 2023 - Current</p>
        <ul style="color: #d0d0d0; line-height: 1.8;">
            <li>Collaborated with team members to brainstorm ideas for social media campaigns promoting ecological initiatives</li>
            <li>Wrote engaging content for various platforms including blogs, social media, and websites</li>
            <li>Performed proofreading and editing to ensure content quality and accuracy</li>
            <li>Researched and created content on environmental topics and sustainability</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)
    
    # Certifications
    st.markdown("### 🏆 Certifications")
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
        <div class="glass-card">
            <p style="color: #ffffff; margin: 10px 0;">🏆 NEC '24 Basic Track - Finalist</p>
            <p style="color: #a0a0a0; font-size: 0.85rem;">January 2024</p>
        </div>
        <div class="glass-card">
            <p style="color: #ffffff; margin: 10px 0;">🐍 Python with Django</p>
            <p style="color: #a0a0a0; font-size: 0.85rem;">February 2025</p>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown("""
        <div class="glass-card">
            <p style="color: #ffffff; margin: 10px 0;">✍️ Content Writing Internship</p>
            <p style="color: #a0a0a0; font-size: 0.85rem;">EARTH5r via Internshala | November 2023</p>
        </div>
        """, unsafe_allow_html=True)
    
    # Hobbies
    st.markdown("### 🎯 Hobbies & Interests")
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
        <div class="glass-card" style="text-align: center;">
            <div style="font-size: 2.5rem; margin-bottom: 10px;">♟️</div>
            <h4 style="color: #00d9ff;">Playing Chess</h4>
            <p style="color: #a0a0a0;">Strategic thinking and problem-solving</p>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown("""
        <div class="glass-card" style="text-align: center;">
            <div style="font-size: 2.5rem; margin-bottom: 10px;">📚</div>
            <h4 style="color: #00d9ff;">Reading Books</h4>
            <p style="color: #a0a0a0;">Expanding knowledge and creativity</p>
        </div>
        """, unsafe_allow_html=True)

# ============== EDUCATION SECTION ==============
elif selected == "Education":
    st.markdown('<h2 class="section-header">My Education</h2>', unsafe_allow_html=True)
    
    # BTech
    st.markdown("""
    <div class="glass-card">
        <h4 style="color: #00d9ff; margin-bottom: 5px;">🎓 Bachelor of Technology (BTech)</h4>
        <p style="color: #00ff88; margin-bottom: 10px;">Computer Engineering | JIS College of Engineering, Kalyani | July 2025</p>
        <p style="color: #a0a0a0;">GPA: <strong style="color: #00d9ff;">9.15</strong></p>
    </div>
    """, unsafe_allow_html=True)
    
    # High School
    st.markdown("""
    <div class="glass-card">
        <h4 style="color: #00d9ff; margin-bottom: 5px;">🏫 High School Diploma (Science)</h4>
        <p style="color: #00ff88; margin-bottom: 10px;">Satish Chandra Memorial School | February 2023</p>
        <p style="color: #a0a0a0;">GPA: <strong style="color: #00d9ff;">84.2%</strong></p>
    </div>
    """, unsafe_allow_html=True)
    
    # Secondary
    st.markdown("""
    <div class="glass-card">
        <h4 style="color: #00d9ff; margin-bottom: 5px;">📖 Secondary Education</h4>
        <p style="color: #00ff88; margin-bottom: 10px;">Satish Chandra Memorial School, Chakdaha | March 2020</p>
        <p style="color: #a0a0a0;">GPA: <strong style="color: #00d9ff;">88.8%</strong></p>
    </div>
    """, unsafe_allow_html=True)

# ============== CONTACT SECTION ==============
elif selected == "Contact":
    st.markdown('<h2 class="section-header" id="contact">Get In Touch</h2>', unsafe_allow_html=True)
    
    st.markdown("""
    <div class="contact-card">
        <p class="contact-title">Let's Connect! 🚀</p>
        <p style="color: #0f0c29; font-size: 1.1rem; margin-bottom: 25px;">
            I'm always open to discussing new projects, creative ideas, or opportunities to be part of your visions.
        </p>
        <div style="margin-top: 20px;">
            <a href="mailto:sampritnandi2004@gmail.com" class="contact-link" style="font-size: 1.1rem;">📧 Email Me</a>
            <a href="https://www.linkedin.com/in/samprit-nandi-39b5828b6" class="contact-link" style="font-size: 1.1rem;">💼 LinkedIn</a>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Contact Form
    st.markdown("### 📝 Send a Message")
    
    col1, col2 = st.columns(2)
    with col1:
        name = st.text_input("Your Name", placeholder="John Doe")
        email = st.text_input("Your Email", placeholder="john@example.com")
    with col2:
        message = st.text_area("Your Message", placeholder="Hi Samprit, I'd like to discuss...", height=100)
    
    if st.button("🚀 Send Message", width="stretch"):
        st.success("Thanks for reaching out! I'll get back to you soon.")
    
    # Contact Info Cards
    st.markdown("### 📬 Other Ways to Reach Me")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("""
        <div class="glass-card" style="text-align: center;">
            <div style="font-size: 2.5rem; margin-bottom: 10px;">📧</div>
            <h4 style="color: #00d9ff;">Email</h4>
            <p style="color: #a0a0a0;">sampritnandi2004@gmail.com</p>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown("""
        <div class="glass-card" style="text-align: center;">
            <div style="font-size: 2.5rem; margin-bottom: 10px;">📱</div>
            <h4 style="color: #00d9ff;">Phone</h4>
            <p style="color: #a0a0a0;">+91 6296209736</p>
        </div>
        """, unsafe_allow_html=True)
    with col3:
        st.markdown("""
        <div class="glass-card" style="text-align: center;">
            <div style="font-size: 2.5rem; margin-bottom: 10px;">📍</div>
            <h4 style="color: #00d9ff;">Location</h4>
            <p style="color: #a0a0a0;">Kalyani, Kolkata</p>
        </div>
        """, unsafe_allow_html=True)
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; padding: 20px; color: #a0a0a0;">
        <p>© 2024 Samprit Nandi. Built with ❤️ using Streamlit.</p>
    </div>
    """, unsafe_allow_html=True)

# Run the app: streamlit run main.py
