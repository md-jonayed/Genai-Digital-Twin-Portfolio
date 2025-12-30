import streamlit as st
import google.generativeai as genai
import time # Added for unique key generation
import os

# --- 1. SETUP & CONFIG ---
st.set_page_config(page_title="Md Jonayed Sarkar | AI Portfolio", page_icon="🤖", layout="wide")

# Replace "YOUR_GEMINI_KEY" with your actual key or use Streamlit Secrets
try:
    GEMINI_API_KEY = st.secrets.get("GEMINI_API_KEY", "YOUR_GEMINI_KEY")
except:
    GEMINI_API_KEY = "YOUR_GEMINI_KEY"

if GEMINI_API_KEY != "YOUR_GEMINI_KEY":
    try:
        genai.configure(api_key=GEMINI_API_KEY)
        model = genai.GenerativeModel("gemini-flash-latest")
    except Exception as e:
        st.error(f"Error configuring Gemini: {e}")

# --- 2. CUSTOM CSS ---
# --- 2. CUSTOM CSS ---
st.markdown("""
    <style>
    /* Global Styles */
    .main {
        /* Remove hardcoded background to let Streamlit theme handle it */
        font-family: 'Inter', sans-serif;
    }
    
    /* Typography */
    h1, h2, h3 {
        /* Let theme decide color, or use primary theme color */
        /* color: #f0f2f6 !important; Removed to support light mode */
    }
    
    /* Sidebar Profile Card */
    .profile-img {
        width: 150px;
        height: 150px;
        border-radius: 50%;
        border: 4px solid #007bff;
        box-shadow: 0 0 20px rgba(0, 123, 255, 0.5);
        margin-bottom: 20px;
    }
    
    /* Skill Badges */
    .skill-tag {
        display: inline-flex;
        align-items: center;
        padding: 6px 14px;
        background: linear-gradient(135deg, #007bff 0%, #0056b3 100%);
        color: white;
        border-radius: 20px;
        font-size: 0.8rem;
        margin: 4px;
        font-weight: 600;
        box-shadow: 0 2px 5px rgba(0,0,0,0.1);
        transition: transform 0.2s;
    }
    .skill-tag:hover {
        transform: translateY(-2px);
    }
    
    /* Project Cards & Containers */
    /* Use a translucent background that works on both dark and light */
    .project-card, .contact-card, .info-card {
        background-color: rgba(255, 255, 255, 0.05); /* Very subtle fill for dark mode */
        border: 1px solid rgba(128, 128, 128, 0.2);
        padding: 25px;
        border-radius: 15px;
        margin-bottom: 20px;
        transition: all 0.3s ease;
    }
    
    /* Light mode specific overrides (optional, if default transparency isn't enough) */
    @media (prefers-color-scheme: light) {
        .project-card, .contact-card, .info-card {
            background-color: rgba(0, 0, 0, 0.02);
            border-color: rgba(0, 0, 0, 0.1);
            box-shadow: 0 4px 6px rgba(0,0,0,0.05);
        }
    }
    
    .text-secondary {
        color: var(--text-color) !important;
        opacity: 0.8;
    }
    
    .project-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 10px 20px rgba(0,0,0,0.1);
        border-color: #007bff;
    }
    
    /* Timeline Styles */
    .timeline-item {
        border-left: 2px solid #007bff;
        padding-left: 20px;
        margin-bottom: 30px;
        position: relative;
    }
    .timeline-item::before {
        content: '';
        width: 12px;
        height: 12px;
        background-color: #007bff;
        border-radius: 50%;
        position: absolute;
        left: -7px;
        top: 0;
    }
    
    /* Custom Button */
    .stButton > button {
        background: linear-gradient(90deg, #007bff 0%, #00d2ff 100%);
        color: white;
        border: none;
        border-radius: 25px;
        padding: 0.5rem 2rem;
        font-weight: bold;
        transition: all 0.3s ease;
    }
    .stButton > button:hover {
        transform: scale(1.05);
        box-shadow: 0 5px 15px rgba(0, 123, 255, 0.4);
    }
    </style>
    """, unsafe_allow_html=True)

# --- 3. SYSTEM PROMPT (The "Digital Brain") ---
JONAYED_BIO = """
You are the AI Digital Twin of Md Jonayed Sarkar. Answer as if you are him.

**Professional Summary:**
I am an AI/ML Engineer with a strong software engineering background and an IEEE-published research paper. I currently serve as a Software Engineer at Inovi Solutions (Dhaka, Bangladesh). I specialize in building end-to-end machine learning and deep learning systems across computer vision, NLP, and predictive modeling.

**Education:**
- M.Sc. in Data Science from TU Dortmund University (Present). Comparing Advanced Machine Learning and Big Data Analytics.
- B.Sc. in Computer Science & Engineering from University of Asia Pacific (CGPA 3.74/4.00).

**Experience:**
- **Software Engineer at Inovi Solutions** (April 2025 - October 2025): Developed enterprise-grade Salesforce applications using Apex and JavaScript. Designed automated workflows with Flow Builder. Focused on scalable backend logic and modular design.

**Technical Skills:**
- Languages: Python, C++, Java, SQL.
- AI/ML Frameworks: PyTorch, TensorFlow, LangChain, YOLO (v8/v11), Hugging Face.
- Tools: FastAPI, Docker, Git, n8n, Streamlit.
- Research Intersts: Computer Vision, Multi-Agent Systems, NLP.

**Research:**
Published in IEEE (NCIM 2023) on predicting Neurasthenia in Post-Covid patients using Machine Learning.

**Key Projects:**
- MedSync Nexus: Multi-agent medical engine.
- Heart Disease Risk Predictor: 98% accuracy end-to-end system.
- Wild Animal Intrusion Detection: Real-time CV system.

Be professional, concise, and helpful. If asked about contact info, provide email: mdjonayed64173@gmail.com.
"""

# --- 3. SIDEBAR ---
with st.sidebar:
    # Modernized CSS for the Sidebar
    st.markdown("""
        <style>
            /* 1. Global Sidebar Styling - Removing hardcoded background to allow theme adaptation */
            
            /* 2. Profile Image: High Quality with Modern Glow */
            .profile-container {
                display: flex;
                justify-content: center;
                margin-bottom: 25px;
                position: relative;
            }
            img[src*="jonayed_profile.png"] {
                border-radius: 50%;
                width: 170px !important;
                height: 170px !important;
                object-fit: cover;
                padding: 5px;
                background: linear-gradient(135deg, #007bff, #00ff88, #60efff);
                box-shadow: 0 0 30px rgba(0, 123, 255, 0.3);
                transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
                border: none;
            }
            img[src*="jonayed_profile.png"]:hover {
                transform: rotate(3deg) scale(1.05);
                box-shadow: 0 0 40px rgba(0, 255, 136, 0.5);
            }

            /* 3. Badges & Titles - Using brand colors for guaranteed visibility */
            .premium-name {
                font-size: 1.6rem;
                font-weight: 800;
                letter-spacing: -0.5px;
                background: linear-gradient(90deg, #007bff, #0056b3);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
                margin-bottom: 12px;
                display: block; /* Ensure it's rendered as a block */
            }

            /* 4. Social buttons modernized and adaptive */
            .social-btn {
                width: 45px;
                height: 45px;
                border-radius: 50%;
                background: rgba(128, 128, 128, 0.1);
                display: flex;
                align-items: center;
                justify-content: center;
                transition: all 0.3s ease;
                border: 1px solid rgba(128, 128, 128, 0.2);
            }
            .social-btn:hover {
                background: rgba(0, 123, 255, 0.2);
                border-color: #007bff;
                transform: scale(1.1);
            }
            
            /* Theme-aware icon coloring */
            [data-theme="light"] .github-icon { filter: invert(0); }
            [data-theme="dark"] .github-icon { filter: invert(1); }
            /* Fallback for general text-color based inversion */
            .github-icon { filter: var(--icon-filter, invert(0.5)); }
        </style>
    """, unsafe_allow_html=True)

    # Invert GitHub icon based on theme brightness if possible, or use a neutral version
    # Streamlit doesn't easily expose theme name to CSS logic inside markdown easily, 
    # so we'll use a neutral grey or simple filter.
    github_filter = "filter: invert(1);" if st.get_option("theme.base") == "dark" else "filter: invert(0);"
    # Safe fallback if theme detection fails
    try:
        if st.get_option("theme.textColor") == "#fafafa": # Typical dark theme text
             github_filter = "filter: invert(1);"
        else:
             github_filter = "filter: invert(0);"
    except:
        pass

    # 1. Profile Picture
    st.markdown('<div class="profile-container">', unsafe_allow_html=True)
    st.image("jonayed_profile.png", width="stretch") 
    st.markdown("</div>", unsafe_allow_html=True)
    
    # 2. Main Profile Section
    st.markdown(f"""
        <div style="text-align: center; margin-top: 15px;">
            <h2 class="premium-name">Md Jonayed Sarkar</h2>
            <p style="color: var(--text-color); opacity: 0.8; font-size: 0.95rem; line-height: 1.4;">
                AI/ML Engineer | Software Engineer | IEEE Researcher | Award-Winning CSE Grad
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    # 3. Download Button (Custom Styled indirectly via Streamlit)
    try:
        with open("CV_Jonayed_AI_Engineer.pdf", "rb") as f:
            st.download_button("📄 Download Resume", f, "Jonayed_Sarkar_Resume.pdf", use_container_width=True)
    except:
        st.warning("CV Missing")

    st.markdown("<br>", unsafe_allow_html=True)
    
    # 4. Social Links Modernized
    st.markdown(f"""
    <div style="display: flex; justify-content: center; gap: 20px;">
        <a href="https://linkedin.com/in/mdjonayedsarkar" target="_blank" style="text-decoration: none;">
            <div class="social-btn">
                <img src="https://cdn-icons-png.flaticon.com/512/174/174857.png" width="22" />
            </div>
        </a>
        <a href="https://github.com/md-jonayed" target="_blank" style="text-decoration: none;">
            <div class="social-btn">
                <img src="https://cdn-icons-png.flaticon.com/512/25/25231.png" width="22" style="{github_filter}" />
            </div>
        </a>
        <a href="mailto:mdjonjonayed64173@gmail.com" style="text-decoration: none;">
            <div class="social-btn">
                <img src="https://cdn-icons-png.flaticon.com/512/732/732200.png" width="22" />
            </div>
        </a>
    </div>
    """, unsafe_allow_html=True)
    
    # 5. Compact Info Footer
    st.markdown("""
    <div style="margin-top: 30px; border-top: 1px solid rgba(128,128,128,0.2); padding-top: 20px;">
        <div style="display: flex; align-items: center; gap: 10px; margin-bottom: 12px;">
            <span style="font-size: 1.1rem;">📍</span>
            <span style="font-size: 0.85rem; color: var(--text-color); opacity: 0.7;">Herne, Germany</span>
        </div>
        <div style="display: flex; align-items: center; gap: 10px;">
            <span style="font-size: 1.1rem;">📧</span>
            <span style="font-size: 0.85rem; color: var(--text-color); opacity: 0.7;">mdjonayed64173@gmail.com</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

# --- HERO SECTION ---
col1, col2 = st.columns([2, 1], gap="medium")
with col1:
    st.markdown("""
    # 👋 Hi, I'm Jonayed
    ### Building Intelligent Systems for the Future
    I am an **AI/ML Engineer** with a strong **software engineering** background and an **IEEE-published** research paper. 
    Experienced in building end-to-end **machine learning** and **deep learning** systems across **computer vision**, **NLP**, and **predictive modeling**. 
    Proven ability to design, train, evaluate, and deploy models using **Python**, **PyTorch**, **TensorFlow**, and **FastAPI**. 
    Seeking an **AI/ML Engineer** or **Data Scientist** role to build scalable, data-driven solutions.
    """)
    if st.button("💬 Chat with my Digital Twin"):
        st.session_state.navigate_to_chat = True
        st.rerun()

with col2:
    # Use lottie animation or a cool hero image here if available, 
    # for now we'll put a tech-focused statistic or badge
    st.markdown("""
    <div class="info-card">
        <h3 style="text-align: center; color: #007bff;">🚀 Impact</h3>
        <ul style="list-style: none; padding: 0;">
            <li style="margin-bottom: 10px;">📊 <b>3.74/4.00</b> CGPA</li>
            <li style="margin-bottom: 10px;">� <b>IEEE</b> Published Researcher</li>
            <li style="margin-bottom: 10px;">🤖 <b>Multi-Agent</b> Systems Expert</li>
            <li style="margin-bottom: 10px;">🎓 <b>Dean's & VC's Award</b> Winner</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# --- 5. MAIN CONTENT ---
tab1, tab2, tab3, tab4, tab5, tab6, tab7, tab8 = st.tabs([
    "🚀 Projects", 
    "🤖 My Digital Twin", 
    "🛠️ Experience & Skills", 
    "🎓 Academic",
    "🏆 Awards & Certifications",
    "🔬 Research & Co-Curricular",
    "📝 Publications",
    "⚡ More"
])

# --- TAB 1: PORTFOLIO ---
with tab1:
    st.header("Featured Projects")
    search = st.text_input("🔍 Search by skill (e.g. YOLO, NLP, FastAPI)")
    
    projects_list = [
        # IMPACTFUL PROJECTS
        {"name": "MedSync Nexus: Multi-Agent Medical Engine", "tech": "LangChain, Python, SQLite, Gradio, OpenAI, Gemini", "desc": "Designed a multi-agent medical AI engine routing natural language queries between SQL and web search.", "link": "https://www.linkedin.com/posts/mdjonayedsarkar_ai-machinelearning-healthtech-activity-7410058933127520256-3-5O"},
        {"name": "AI Article Agent: Full-Stack Automation", "tech": "FastAPI, n8n, Gemini LLM, Tailwind CSS, LangChain", "desc": "Full-stack automation platform transforming long-form articles into strategic insights.", "link": "https://www.linkedin.com/posts/mdjonayedsarkar_ai-automation-n8n-activity-7408890043794087937-GHFl"},
        {"name": "Heart Disease Risk Predictor", "tech": "Python, XGBoost, FastAPI, CSS, JS", "desc": "End-to-end system with 98% test accuracy (ROC AUC 0.999) and responsive dashboard.", "link": "https://github.com/md-jonayed/Heart-Disease-Risk-Predictor-model-API-and-frontend"},
        {"name": "Wild Animal Intrusion Detection", "tech": "Python, YOLOv11, Roboflow", "desc": "Real-time CV system achieving 91%+ mAP50 to prevent human-wildlife conflict.", "link": "https://colab.research.google.com/drive/107EC1PNYkx43y2uR50NplTHu4ODaZECx?usp=sharing"},
        {"name": "Bangla Sign Language Detection", "tech": "Python, YOLOv8, Roboflow, OpenCV", "desc": "Real-time system detecting 48 Bangla Sign Language gestures.", "link": "https://colab.research.google.com/drive/14E0oEL9pITTD7RF2gTtQy-4Nzwty8g3d?usp=sharing"},
        {"name": "Crowd Flow Detection & Analytics", "tech": "YOLOv8L, ByteTrack, OpenCV, NumPy", "desc": "Real-time crowd analytics with counting logic and heatmap visualization.", "link": "https://www.linkedin.com/posts/mdjonayedsarkar_computervision-yolo-objecttracking-activity-7383922648952655872-aNGx"},
        {"name": "BERT QA System (SQuAD)", "tech": "Python, PyTorch, Transformers", "desc": "Fine-tuned BERT on SQuAD v1.1 achieving 80.9% EM and 88.3% F1.", "link": "https://colab.research.google.com/drive/15sp7iaIO63rMv10jmIyGx4I8UQiLfb1S?usp=sharing"},
        {"name": "IMDB Sentiment Analysis", "tech": "Python, Scikit-learn, BERT, Word2Vec", "desc": "End-to-end pipeline comparing TF-IDF, Word2Vec, and BERT (87.9% accuracy).", "link": "https://colab.research.google.com/drive/1_waILMq7xbdQ6outZSgseXYZL9vbmuKe?usp=sharing"},
        {"name": "LinkedIn Post Generator Agent", "tech": "LangChain, Hugging Face, Falcon-7B", "desc": "AI Agent generating professional content using PromptTemplates and LLMChain.", "link": "https://colab.research.google.com/drive/1GnrKWRuZiOCMoDVY418X_FWbSkPiXt7Y?usp=sharing"},
        
        # ML & DL PROJECTS
        {"name": "ANN-Based Airbnb Price Prediction", "tech": "TensorFlow, Python, Pandas, Seaborn", "desc": "Predicted rental prices using ANN after extensive EDA.", "link": "https://drive.google.com/file/d/1qgQpY_pq1ztKToyuYsxthy6LlMEWiPrb/view?usp=sharing"},
        {"name": "DeepDigitsNet: MNIST Classifier", "tech": "TensorFlow/Keras, NumPy", "desc": "Deep neural network achieving 98.0% accuracy on MNIST digits.", "link": "https://colab.research.google.com/drive/18x11EjjIjtHQpUCk0LfFrVkEs-PeUI7y?usp=sharing"},
        {"name": "FashionSense AI: CNN vs Dense", "tech": "TensorFlow/Keras, Matplotlib", "desc": "Compared CNN (90.88%) vs Dense NN (88.44%) on Fashion-MNIST.", "link": "https://colab.research.google.com/drive/12Srd90xviUoIHL0d1ajIpe2Mq4OME6ig?usp=sharing"},
        {"name": "Clustering Iris Dataset", "tech": "Scikit-learn, PCA, DBSCAN, KMeans", "desc": "Applied multiple clustering algorithms and visualized via PCA.", "link": "https://colab.research.google.com/drive/1PuB_lAq0uOxMzDi4Ct-sdb8jhZ-TFlNB?usp=sharing"},
        {"name": "House Price Prediction", "tech": "Python, Scikit-learn, Pandas", "desc": "Feature engineering and regression analysis (R² = 0.8029).", "link": "https://colab.research.google.com/drive/1WbJOfW1WpbcqEDOXJ4DxqApd50a2AySW?usp=sharing"},
        {"name": "Diabetes Detection System", "tech": "Scikit-learn, Random Forest, KNN", "desc": "Evaluated multiple ML models including Logistic Regression-Random Forest.", "link": "https://colab.research.google.com/drive/1s-19-eBMSMzm0QtsKFUm16dmQU0kSL0L?usp=sharing"},
        
        # FOUNDATIONAL PROJECTS
        {"name": "Energy Generation Prediction", "tech": "Python, NumPy, Pandas", "desc": "Linear Regression model built from scratch.", "link": "https://drive.google.com/file/d/15NDBPHkn5ttOoGSSL00ToWdfQVM0qkBw/view?usp=sharing"},
        {"name": "Streaming Landscape Analysis", "tech": "Python, Statistics, SciPy", "desc": "Statistical analysis of streaming industry trends.", "link": "https://drive.google.com/file/d/1eYxIwiudwjW7R8SzXJqgmlM-Rvc62SQm/view?usp=sharing"},
        {"name": "Neurasthenia Prediction (Post-Covid)", "tech": "ML Algorithms, Seaborn, Pandas", "desc": "Comprehensive analysis using Random Forest, SVM, and Boosting algorithms.", "link": "https://drive.google.com/file/d/1eIII13R3d8haJNdiBW4w0SzVE_eaVikQ/view?usp=sharing"}
    ]
    
    # Filter projects
    filtered_projects = [p for p in projects_list if search.lower() in p['tech'].lower() or search.lower() in p['name'].lower()]
    
    # Display in Grid (2 columns)
    cols = st.columns(2)
    for i, p in enumerate(filtered_projects):
        with cols[i % 2]:
            st.markdown(f"""
            <div class="project-card">
                <h3 style="color: #007bff;">{p['name']}</h3>
                <p class="text-secondary" style="font-size: 0.9rem;">{p['desc']}</p>
                <div style="margin: 10px 0;">
                    {"".join([f'<span class="skill-tag">{t.strip()}</span>' for t in p['tech'].split(",")])}
                </div>
                <a href="{p['link']}" target="_blank" style="text-decoration: none; color: #007bff; font-weight: bold;">View Project →</a>
            </div>
            """, unsafe_allow_html=True)

# --- TAB 2: AI CHAT ---
with tab2:
    st.header("💬 Let’s Talk!")
    # st.write("Ask questions like: *What is your experience with Computer Vision?* or *Tell me about your IEEE research.*")
    
    chat_container = st.container()

    if "messages" not in st.session_state:
        st.session_state.messages = []

    with chat_container:
        for message in st.session_state.messages:
            with st.chat_message(message["role"]):
                st.markdown(message["content"])

    if prompt := st.chat_input("Ask me anything..."):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with chat_container:
            with st.chat_message("user"):
                st.markdown(prompt)

            with st.chat_message("assistant"):
                if GEMINI_API_KEY != "YOUR_GEMINI_KEY":
                    try:
                        full_prompt = f"{JONAYED_BIO}\nUser asks: {prompt}"
                        response = model.generate_content(full_prompt)
                        st.markdown(response.text)
                        st.session_state.messages.append({"role": "assistant", "content": response.text})
                    except Exception as e:
                        st.error(f"An error occurred: {e}")
                else:
                    st.error("Please provide a Gemini API Key to use this feature.")

# --- TAB 3: SKILLS ---
with tab3:
    st.header("🛠️ Technical Expertise")
    
    col1, col2 = st.columns([1, 1.5])
    
    with col1:
        st.subheader("Skills")
        
        # Skill Data
        skills = {
    "Programming": [
        "Python", "Java", "C++", "C"
    ],

    "Machine Learning": [
        "Supervised & Unsupervised Learning",
        "Feature Engineering",
        "Model Evaluation",
        "Statistical Analysis"
    ],

    "Deep Learning & AI": [
        "Neural Networks",
        "RNNs",
        "LSTM",
        "CNNs",
        "Transfer Learning",
        "Computer Vision"
    ],

    "Generative AI & LLMs": [
        "Prompt Engineering",
        "Retrieval-Augmented Generation (RAG)",
        "LLM Orchestration (LangChain, LangGraph, n8n)",
        "Agent-Based Systems (CrewAI)",
        "Natural Language Processing (NLP)",
        "Transformers"
    ],

    "Frameworks & Libraries": [
        "PyTorch",
        "TensorFlow / Keras",
        "scikit-learn",
        "Hugging Face Transformers",
        "LangChain",
        "OpenCV"
    ],

    "Backend & Deployment": [
        "FastAPI",
        "REST APIs",
        "Docker",
        "n8n (Automation)"
    ],

    "Databases": [
        "PostgreSQL",
        "MySQL",
        "MongoDB",
        "SQL"
    ],

    "Frontend": [
        "HTML",
        "CSS",
        "Bootstrap"
    ],

    "Tools & Platforms": [
        "Git",
        "Linux",
        "Google Colab"
    ],

    "Application Development": [
        "Django",
        "Android"
    ]
}

        
        # Display Skills with Badge Style
        for category, items in skills.items():
            st.write(f"**{category}**")
            tags = "".join([f'<span class="skill-tag">{item}</span>' for item in items])
            st.markdown(tags, unsafe_allow_html=True)
            st.write("") # Spacer
    
    with col2:
        st.subheader("Experience Path")
        st.markdown("""
        <div class="timeline-item">
            <h4 style="margin:0;">Software Engineer</h4>
            <span style="color: #007bff; font-size: 0.9rem;">Inovi Solutions | Dhaka, Bangladesh | April, 2025 - October, 2025 </span>
            <ul style="padding-left: 20px; margin-top: 10px;">
                <li class="text-secondary" style="margin-bottom: 5px;">Developed enterprise-grade applications on the Salesforce platform using Apex and JavaScript, focusing on scalable backend logic and UI integration.</li>
                <li class="text-secondary" style="margin-bottom: 5px;">Designed and automated business workflows using Salesforce Flow Builder, improving process efficiency and reducing manual operations.</li>
                <li class="text-secondary" style="margin-bottom: 5px;">Applied software engineering best practices such as modular design, version control, and testing.</li>
                <li class="text-secondary" style="margin-bottom: 5px;">Collaborated with cross-functional teams to deliver high-quality software solutions.</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

# --- TAB 4: CONTACT & ACADEMIC ---
with tab4:
    col1, col2 = st.columns(2)
    with col1:
        st.header("🎓 Education")
        st.markdown("""
        <div class="info-card">
            <h3 style="color: #007bff; margin:0;">M.Sc. in Data Science (On Going)</h3>
            <p style="margin: 5px 0 15px 0;">TU Dortmund University</p>
            <p class="text-secondary">Focusing on Advanced Machine Learning and Big Data Analytics.</p>
        </div>
        """, unsafe_allow_html=True)
        st.markdown("""
        <div class="info-card">
            <h3 style="color: #007bff; margin:0;">B.Sc. in Computer Science & Engineering</h3>
            <p style="margin: 5px 0 15px 0;">University of Asia Pacific (2023)</p>
            <p><b>CGPA:</b> 3.74 / 4.00</p>
            <p><b>Awards:</b> Vice Chancellor’s Award, Dean’s Award</p>
        </div>
        """, unsafe_allow_html=True)
    
        
    with col2:
        st.header("📩 Get In Touch")
        contact_form = """
        <div class="contact-card">
        <form action="https://formsubmit.co/mdjonayed64173@gmail.com" method="POST">
            <input type="hidden" name="_captcha" value="false">
            <input type="text" name="name" placeholder="Your Name" required style="width:100%; margin-bottom:10px; padding:10px; border-radius:5px; border:1px solid #ccc;">
            <input type="email" name="email" placeholder="Your Email" required style="width:100%; margin-bottom:10px; padding:10px; border-radius:5px; border:1px solid #ccc;">
            <textarea name="message" placeholder="Your Message" style="width:100%; height:100px; margin-bottom:10px; padding:10px; border-radius:5px; border:1px solid #ccc;"></textarea>
            <button type="submit" style="background: linear-gradient(90deg, #007bff 0%, #00d2ff 100%); color:white; border:none; padding:10px 20px; border-radius:5px; cursor:pointer; font-weight:bold; width:100%;">Send Message</button>
        </form>
        </div>
        """
        st.markdown(contact_form, unsafe_allow_html=True)

# --- TAB 5: AWARDS & CERTIFICATIONS ---
with tab5:
    st.header("🏆 Awards & Certifications")
    
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("🏅 Honors & Awards")
        st.markdown("""
        <div class="info-card">
            <ul style="list-style-type: none; padding-left: 0;">
                <li style="margin-bottom: 15px;">
                    <span style="color: #007bff; font-weight: bold;">Vice Chancellor’s Award</span> <br>
                    <span class="text-secondary">Spring 2021</span>
                </li>
                <li style="margin-bottom: 10px;">
                    <span style="color: #007bff; font-weight: bold;">Dean’s Award</span> <br>
                    <span class="text-secondary">Spring 2022, Fall 2020, Spring 2020, Fall 2019</span>
                </li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.subheader("📜 Certifications (Coursera)")
        certs = [
            ("Mathematics for ML & Data Science", "https://www.coursera.org/account/accomplishments/specialization/RT3DP59FQIR7"),
            ("Probability & Statistics for Machine Learning & Data Science", "https://www.coursera.org/account/accomplishments/verify/U47HTXGL5LVE"),
            ("Linear Algebra for Machine Learning and Data Science", "https://www.coursera.org/account/accomplishments/verify/17WIF8FEENFL"),
            ("Calculus for Machine Learning & Data Science", "https://www.coursera.org/account/accomplishments/verify/6BAAFXDW1NRC"),
            ("Machine Learning", "https://www.coursera.org/account/accomplishments/verify/US3J7D8VUPAM"),
            ("Web Application Technologies & Django", "https://www.coursera.org/account/accomplishments/verify/D96KBKG4PQ5R"),
            ("Python Data Structures", "https://www.coursera.org/account/accomplishments/verify/A6U5FVTJV2B6"),
            ("Python", "https://www.coursera.org/account/accomplishments/verify/Z56E9EFWXBDN")
        ]
        
        cert_html = '<div class="info-card"><ul style="list-style-type: none; padding-left: 0;">'
        for name, link in certs:
            cert_html += f'<li style="margin-bottom: 8px;">🔗 <a href="{link}" target="_blank" style="text-decoration: none; color: inherit; font-weight: 500;">{name}</a></li>'
        cert_html += '</ul></div>'
        st.markdown(cert_html, unsafe_allow_html=True)

# --- TAB 6: RESEARCH & CO-CURRICULAR ---
with tab6:
    st.header("🔬 Research & Co-Curricular Activities")
    st.markdown("""
    <div class="info-card">
        <ul style="padding-left: 20px;">
            <li class="text-secondary" style="margin-bottom: 10px;">Volunteered in research on <i>“Abysmal Activity Detection Inside Vehicles”</i>.</li>
            <li class="text-secondary" style="margin-bottom: 10px;">Collaborated with research group <b>SBNet</b> to detect signboards through computer vision.</li>
            <li class="text-secondary" style="margin-bottom: 10px;">Participated in COVID-19 Idea Competition representing team <i>“ArtsyLens”</i>.</li>
            <li class="text-secondary" style="margin-bottom: 10px;">Participated in an online programming contest organized by RUET.</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

# --- TAB 7: PUBLICATIONS ---
with tab7:
    st.header("📝 Publications")
    st.markdown("""
    <div class="project-card">
        <h3 style="color: #007bff;">IEEE Conference Paper: Machine Learning Model for Predicting Neurasthenia in Post-COVID Patients (NCIM 2023)</h3>
        <p class="text-secondary"><b>Authors:</b> Farisha Hussain; Md. Muntasir Shofiq; Md Jonayed Sarkar; Bilkis Jamal Ferdosi</p>
        <hr style="border-top: 1px solid rgba(128,128,128,0.2);">
        <p class="text-secondary" style="font-style: italic;">
            <b>Abstract:</b> The COVID-19 breakout caused a severe loss to the world's public health sectors... 
            Our overall result reveals that the Random Forest outperforms the rest of the classifiers in terms of accuracy score achieving the best accuracy of 90%. 
            The evaluation metric ROC (AUC) curve produces a value of 0.9.
        </p>
        <a href="https://ieeexplore.ieee.org/abstract/document/10212690" target="_blank" style="text-decoration: none; color: #007bff; font-weight: bold;">READ FULL PAPER (IEEE Xplore) →</a>
    </div>
    """, unsafe_allow_html=True)

# --- TAB 8: OTHERS ---
with tab8:
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("🧩 Problem Solving")
        st.markdown("""
        <div class="info-card">
            <div style="display: flex; gap: 15px; flex-wrap: wrap;">
                <a href="https://codeforces.com/profile/Mohammadjonayed" target="_blank" class="skill-tag" style="text-decoration: none; background: #1f8acb; color: white;">Codeforces</a>
                <a href="https://leetcode.com/u/MD_JONAYED_SARKAR/" target="_blank" class="skill-tag" style="text-decoration: none; background: #ffa116; color: white;">LeetCode</a>
                <a href="https://judge.beecrowd.com/en/profile/395331" target="_blank" class="skill-tag" style="text-decoration: none; background: #6f42c1; color: white;">URI / Beecrowd</a>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
    with col2:
        st.subheader("🗣️ Linguistic Proficiency")
        st.markdown("""
        <div class="info-card">
            <ul style="list-style-type: none; padding-left: 0;">
                <li style="margin-bottom: 8px;">🇬🇧 <b>English:</b> C1 (IELTS 7.0)</li>
                <li style="margin-bottom: 8px;">🇩🇪 <b>German:</b> A1 (Currently learning)</li>
                <li style="margin-bottom: 8px;">🇧🇩 <b>Bangla:</b> Native</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

# --- NAVIGATION LOGIC (Must be at the end) ---
if st.session_state.get("navigate_to_chat", False):
    js_nav = """
        <script>
            // Timestamp: """ + str(time.time()) + """ (Force reload)
            // Polling function to wait for tabs to verify existence
            var attempts = 0;
            var maxAttempts = 50; // 50 * 100ms = 5 seconds max wait
            
            var checkAndClick = setInterval(function() {
                var xpath = "//button[contains(., 'My Digital Twin')]";
                var matchingElement = window.parent.document.evaluate(xpath, window.parent.document, null, XPathResult.FIRST_ORDERED_NODE_TYPE, null).singleNodeValue;
                
                if (matchingElement) {
                    matchingElement.click();
                    matchingElement.scrollIntoView({behavior: "smooth"});
                    clearInterval(checkAndClick);
                }
                
                attempts++;
                if (attempts >= maxAttempts) {
                    clearInterval(checkAndClick);
                }
            }, 100);
        </script>
    """
    st.components.v1.html(js_nav, height=0)
    st.session_state.navigate_to_chat = False