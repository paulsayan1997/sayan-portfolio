import streamlit as st
from streamlit_option_menu import option_menu

##-------------CSS----------------------

st.markdown("""
<style>

/* Remove Streamlit image padding */
[data-testid="stImage"] {
    background: none !important;
}

/* Profile image container */
.profile-img {
    width: 260px;
    height: 360px;
    overflow: hidden;
    border-radius: 18px;
    box-shadow: 0 25px 50px rgba(0,0,0,0.7);
}

/* Image itself */
.profile-img img {
    width: 100%;
    height: 100%;
    object-fit: cover;
    border-radius: 18px;
}

</style>
""", unsafe_allow_html=True)

####-------------------------------------------

st.markdown("""
<style>

/* Center image vertically inside column */
.image-wrapper {
    display: flex;
    align-items: center;
    height: 100%;
}

/* Profile image container */
.profile-img {
    width: 260px;
    height: 360px;
    overflow: hidden;
    border-radius: 18px;
    box-shadow: 0 25px 50px rgba(0,0,0,0.7);
}

.profile-img img {
    width: 100%;
    height: 100%;
    object-fit: cover;
    border-radius: 18px;
}

</style>
""", unsafe_allow_html=True)




# ----------------- PAGE CONFIG -----------------
st.set_page_config(
    page_title="Sayan Paul | Data Engineer",
    page_icon="📊",
    layout="wide"
)

# ----------------- SIDEBAR -----------------
with st.sidebar:
    selected = option_menu(
        menu_title="Sayan Paul",
        options=[
            "Home",
            "About",
            "Tech Stack",
            "Experience",
            "Projects",
            "Certifications",
            "Contact"
        ],
        icons=[
            "house",
            "person",
            "cpu",
            "briefcase",
            "kanban",
            "award",
            "envelope"
        ],
        default_index=0,
    )

# ----------------- HOME -----------------
if selected == "Home":
    col1, col2 = st.columns([1, 2], gap="large")

    with col1:
        # st.markdown('<div class="image-wrapper">', unsafe_allow_html=True)
        # st.markdown('<div class="profile-img">', unsafe_allow_html=True)
        st.image("assets/profile.jpg")
        st.markdown('</div></div>', unsafe_allow_html=True)


    with col2:
        st.markdown("<br><br>", unsafe_allow_html=True)

        st.markdown(
            '<h1 class="gradient-text">👋 Hi, I’m Sayan Paul</h1>',
            unsafe_allow_html=True
        )

        st.markdown(
            "### Senior Data Engineer | Cloud & Analytics"
        )

        st.write("""
        I design **scalable data platforms**, build **enterprise-grade pipelines**,  
        and transform raw data into **business intelligence**.
        """)

        st.markdown("📍 **India** &nbsp;&nbsp; 🌍 **Open to Global Opportunities**")

# ----------------- ABOUT -----------------
elif selected == "About":
    st.header("About Me")
    st.write("""
    - Data Engineer with strong experience in **Databricks, PySpark, SQL**
    - Expertise in **Azure & AWS**
    - Built **data warehouses, ETL pipelines, audit frameworks**
    - Working with **large-scale enterprise data**
    - Passionate about **analytics, automation, and startups**
    """)

# ----------------- TECH STACK -----------------
elif selected == "Tech Stack":
    st.header("⚙️ Tech Stack")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="card">
        <h4>📊 Data & Analytics</h4>
        PySpark<br>
        SQL<br>
        Delta Lake<br>
        Data Modeling
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="card">
        <h4>☁️ Cloud</h4>
        Azure (ADF, ADLS, Synapse)<br>
        AWS (S3, Glue, Athena)
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="card">
        <h4>🛠 Tools</h4>
        Databricks<br>
        Power BI<br>
        Git & CI/CD
        </div>
        """, unsafe_allow_html=True)

# ----------------- EXPERIENCE -----------------
elif selected == "Experience":
    st.header("Professional Experience")

    st.markdown("""
    **Senior Data Engineer**  
    *Enterprise Data Platforms*

    - Designed scalable ETL pipelines  
    - Built audit & reconciliation frameworks  
    - Optimized Spark jobs for performance  
    - Worked with large financial datasets  
    """)

# ----------------- PROJECTS -----------------
elif selected == "Projects":
    st.header("🚀 Projects")

    st.markdown("""
    <div class="card">
    <h4>📊 Data Quality & Audit Framework</h4>
    Automated reconciliation, delta audit tables, run tracking.
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown("""
    <div class="card">
    <h4>⚡ Databricks Code Scanner</h4>
    Recursive notebook & script scanning with line-level reporting.
    </div>
    """, unsafe_allow_html=True)


# ----------------- CERTIFICATIONS -----------------
elif selected == "Certifications":
    st.header("Certifications")
    st.write("""
    - Microsoft DP-203 – Data Engineering on Azure  
    - Databricks Data Engineer Associate  
    """)

# ----------------- CONTACT -----------------
elif selected == "Contact":
    st.header("Contact Me")

    st.write("📧 Email: sayanpaul@email.com")
    st.write("💼 LinkedIn: linkedin.com/in/sayanpaul")
    st.write("🐙 GitHub: github.com/sayanpaul")

    st.download_button(
        label="📄 Download Resume",
        data=open("assets/resume.pdf", "rb"),
        file_name="Sayan_Paul_Resume.pdf"
    )
