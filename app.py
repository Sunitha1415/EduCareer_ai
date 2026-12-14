
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="EduCareer AI",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------- CUSTOM CSS ----------

st.markdown("""
<style>

.stApp {
    background-color: #f4f6fb;
    font-family: Arial, sans-serif;
}

[data-testid="stMainBlockContainer"] {
    max-width: 100% !important;
    padding: 2rem 3rem !important;
}

[data-testid="stSidebar"] {
    background-color: #14213d;
    min-width: 270px;
}

[data-testid="stSidebar"] * {
    color: white;
}

h1 {
    font-size: 36px !important;
    color: #173b70 !important;
}

h2 {
    font-size: 27px !important;
    color: #173b70 !important;
}

h3 {
    font-size: 21px !important;
    color: #173b70 !important;
}

p {
    font-size: 16px !important;
}

.hero {
    background: linear-gradient(120deg, #173b70, #3275c5);
    padding: 35px;
    border-radius: 15px;
    margin-bottom: 30px;
}

.hero h1 {
    color: white !important;
}

.hero p {
    color: #e5efff;
}

.metric-card {
    background: white;
    padding: 25px;
    border-radius: 14px;
    border: 1px solid #e1e7f0;
    min-height: 145px;
}

.metric-label {
    color: #64748b;
    font-size: 16px;
}

.metric-number {
    color: #173b70;
    font-size: 34px;
    font-weight: bold;
    margin: 12px 0;
}

.feature-card {
    background: white;
    padding: 24px;
    border-radius: 14px;
    border: 1px solid #e1e7f0;
    min-height: 155px;
    margin-bottom: 18px;
}

.feature-card h3 {
    font-size: 20px !important;
}

.feature-card p {
    color: #64748b;
}

.stButton button {
    background: #245ca5;
    color: white;
    border-radius: 8px;
    font-size: 16px;
}

@media(max-width: 768px) {
    [data-testid="stMainBlockContainer"] {
        padding: 1rem !important;
    }
}

</style>
""", unsafe_allow_html=True)


# ---------- SIDEBAR ----------

st.sidebar.markdown("# 🎓 EduCareer AI")

st.sidebar.caption(
    "EDUCATION & CAREER INTELLIGENCE"
)

st.sidebar.divider()

page = st.sidebar.radio(
    "MAIN MENU",
    [
        "Dashboard",
        "AI Admission Assistant",
        "Student Management",
        "Performance Prediction",
        "Resume Analyzer",
        "Career Recommendation",
        "Learning Path",
        "Interview Preparation"
    ]
)

st.sidebar.divider()

st.sidebar.markdown("### 🚀 Student Success")
st.sidebar.caption("Smart Learning | Better Careers")


# ---------- DASHBOARD ----------

if page == "Dashboard":

    st.markdown("""
    <div class="hero">
        <h1>Welcome to EduCareer AI 👋</h1>
        <p>
        Your intelligent platform for academic success,
        skill development and career growth.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("Dashboard Overview")

    metrics = [
        ("Total Students", "250", "Registered learners"),
        ("Average Score", "78%", "Academic performance"),
        ("Career Paths", "12", "Available career tracks"),
        ("AI Modules", "7", "Smart platform features")
    ]

    cols = st.columns(4)

    for col, item in zip(cols, metrics):

        label, value, description = item

        with col:

            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">{label}</div>
                <div class="metric-number">{value}</div>
                <div class="metric-label">{description}</div>
            </div>
            """, unsafe_allow_html=True)

    st.subheader("Explore 7 AI Platform Modules")

    features = [
        ("🎓", "AI Admission Assistant",
         "Check admission eligibility and explore courses."),

        ("👨‍🎓", "Smart Student Management",
         "Manage student profiles and academic records."),

        ("📈", "Performance Prediction",
         "Predict student academic performance."),

        ("📄", "AI Resume Analyzer",
         "Upload and analyze student resumes."),

        ("💼", "Career Recommendation",
         "Discover careers based on your skills."),

        ("📚", "Personalized Learning Path",
         "Create personalized learning roadmaps."),

        ("🎤", "Interview Preparation",
         "Practice technical and HR questions.")
    ]

    for i in range(0, 7, 3):

        cols = st.columns(3)

        for col, feature in zip(cols, features[i:i+3]):

            icon, title, description = feature

            with col:

                st.markdown(f"""
                <div class="feature-card">
                    <h3>{icon} {title}</h3>
                    <p>{description}</p>
                </div>
                """, unsafe_allow_html=True)

    st.divider()

    st.markdown("""
    <div style="text-align:center; padding:20px;
    color:#64748b;">
        EduCareer AI | AI-Powered Education & Career Platform
    </div>
    """, unsafe_allow_html=True)


elif page == "AI Admission Assistant":

    st.title("🎓 AI Admission Assistant")
    st.write("Check your admission eligibility based on your academic marks.")

    st.markdown("---")

    st.subheader("Enter Student Details")

    col1, col2 = st.columns(2)

    with col1:
        student_name = st.text_input("Student Name")
        course = st.selectbox(
            "Select Course",
            ["B.Tech", "B.Sc", "B.Com", "BBA", "MBA", "MCA"]
        )
        marks = st.number_input(
            "Your Percentage (%)",
            min_value=0.0,
            max_value=100.0,
            value=75.0
        )

    with col2:
        college = st.text_input("Preferred College")
        category = st.selectbox(
            "Select Category",
            ["General", "OBC", "SC", "ST", "Other"]
        )
        cutoff = st.number_input(
            "College Cutoff (%)",
            min_value=0.0,
            max_value=100.0,
            value=60.0
        )

    st.markdown("---")

    if st.button("Check Admission Eligibility", use_container_width=True):

        if student_name.strip() == "":
            st.warning("Please enter your name.")

        elif college.strip() == "":
            st.warning("Please enter your preferred college.")

        else:
            st.subheader("Admission Assessment")

            if marks >= cutoff:
                st.success("You meet the entered cutoff requirement!")
                st.write("**Status:** Eligible based on the cutoff entered.")
            else:
                st.error("You do not meet the entered cutoff requirement.")
                st.write("**Status:** Below the entered cutoff.")

            difference = marks - cutoff

            st.metric("Your Percentage", f"{marks:.2f}%")
            st.metric("College Cutoff", f"{cutoff:.2f}%")
            st.metric("Difference", f"{difference:+.2f}%")

            st.info(
                "This is a demo eligibility assessment. "
                "Actual admission depends on official college rules, "
                "entrance exams, category reservations and seat availability."
            )


elif page == "Student Management":

    st.title("👨‍🎓 Smart Student Management")
    st.write("Add, view, and manage student records.")

    st.markdown("---")


    # Initialize student database
    if "students" not in st.session_state:
        st.session_state.students = []

    st.subheader("➕ Add New Student")

    col1, col2 = st.columns(2)

    with col1:
        student_id = st.text_input("Student ID")
        student_name = st.text_input("Student Name", key="management_name")
        email = st.text_input("Email Address")

    with col2:
        course = st.selectbox(
            "Course",
            ["B.Tech", "B.Sc", "B.Com", "BBA", "MBA", "MCA"],
            key="management_course"
        )
        year = st.selectbox(
            "Academic Year",
            ["1st Year", "2nd Year", "3rd Year", "4th Year"]
        )
        percentage = st.number_input(
            "Percentage",
            min_value=0.0,
            max_value=100.0,
            value=75.0,
            key="management_percentage"
        )

    if st.button("Add Student", use_container_width=True):

        if not student_id.strip() or not student_name.strip():
            st.warning("Please enter Student ID and Student Name.")

        elif any(s["ID"] == student_id.strip()
                 for s in st.session_state.students):
            st.error("This Student ID already exists.")

        else:
            st.session_state.students.append({
                "ID": student_id.strip(),
                "Name": student_name.strip(),
                "Email": email,
                "Course": course,
                "Year": year,
                "Percentage": percentage
            })

            st.success("Student added successfully!")

    st.markdown("---")

    st.subheader("📋 Student Records")

    if st.session_state.students:

        st.metric(
            "Total Students",
            len(st.session_state.students)
        )

        st.dataframe(
            st.session_state.students,
            use_container_width=True
        )

        delete_id = st.text_input("Enter Student ID to delete")

        if st.button("Delete Student"):
            original_count = len(st.session_state.students)

            st.session_state.students = [
                s for s in st.session_state.students
                if s["ID"] != delete_id.strip()
            ]

            if len(st.session_state.students) < original_count:
                st.success("Student deleted successfully!")
            else:
                st.warning("Student ID not found.")

    else:
        st.info("No student records available. Add your first student above.")


elif page == "Performance Prediction":

    st.title("📈 Student Performance Prediction")
    st.write("Analyze student academic performance and estimate future results.")

    st.markdown("---")

    st.subheader("Enter Student Academic Details")

    col1, col2 = st.columns(2)

    with col1:
        student_name = st.text_input("Student Name", key="performance_name")
        attendance = st.slider("Attendance (%)", 0, 100, 80)
        assignment = st.slider("Assignment Marks (%)", 0, 100, 75)

    with col2:
        internal = st.slider("Internal Exam Marks (%)", 0, 100, 70)
        previous = st.slider("Previous Exam Marks (%)", 0, 100, 75)

    st.markdown("---")

    if st.button("Predict Performance", use_container_width=True):

        if not student_name.strip():
            st.warning("Please enter the student name.")

        else:
            # Demo weighted score calculation
            predicted_score = (
                attendance * 0.20 +
                assignment * 0.20 +
                internal * 0.30 +
                previous * 0.30
            )

            st.subheader("📊 Performance Analysis")

            col1, col2 = st.columns(2)

            with col1:
                st.metric("Predicted Score", f"{predicted_score:.2f}%")

            with col2:
                if predicted_score >= 75:
                    st.success("Excellent Performance")
                elif predicted_score >= 50:
                    st.warning("Average Performance")
                else:
                    st.error("Needs Improvement")

            st.progress(int(predicted_score))

            st.subheader("📌 Individual Performance")

            st.write(f"Attendance: {attendance}%")
            st.write(f"Assignment: {assignment}%")
            st.write(f"Internal Marks: {internal}%")
            st.write(f"Previous Exam: {previous}%")

            st.subheader("💡 Recommendations")

            if attendance < 75:
                st.write("- Improve class attendance.")

            if assignment < 60:
                st.write("- Complete assignments regularly.")

            if internal < 50:
                st.write("- Focus more on internal examinations.")

            if previous < 50:
                st.write("- Practice previous question papers.")

            if predicted_score >= 75:
                st.success("Keep maintaining your academic performance!")

            st.info(
                "This is a demo prediction based on weighted scores, "
                "not a trained machine-learning model."
            )


elif page == "Resume Analyzer":

    from io import BytesIO
    from pypdf import PdfReader
    from docx import Document

    st.title("📄 AI Resume Analyzer")
    st.write("Upload your resume and analyze your skills and profile.")

    st.markdown("---")

    st.subheader("Upload Your Resume")

    uploaded_file = st.file_uploader(
        "Choose your resume",
        type=["pdf", "docx", "txt"]
    )

    if uploaded_file is not None:

        file_name = uploaded_file.name
        file_extension = file_name.split(".")[-1].lower()

        resume_text = ""

        try:
            if file_extension == "pdf":
                pdf = PdfReader(BytesIO(uploaded_file.read()))

                for page_content in pdf.pages:
                    resume_text += page_content.extract_text() or ""

            elif file_extension == "docx":
                document = Document(BytesIO(uploaded_file.read()))

                for paragraph in document.paragraphs:
                    resume_text += paragraph.text + "\n"

            elif file_extension == "txt":
                resume_text = uploaded_file.read().decode(
                    "utf-8", errors="ignore"
                )

            if not resume_text.strip():
                st.warning("No readable text found in this resume.")

            else:
                st.success("Resume uploaded and text extracted successfully!")

                st.markdown("---")
                st.subheader("📊 Resume Analysis")

                skills = [
                    "Python", "Java", "C", "C++", "HTML",
                    "CSS", "JavaScript", "SQL", "Machine Learning",
                    "Data Science", "AI", "Communication",
                    "Leadership", "Teamwork", "Problem Solving",
                    "React", "Django", "Flask", "Excel",
                    "Power BI", "Cloud Computing"
                ]

                resume_lower = resume_text.lower()

                found_skills = [
                    skill for skill in skills
                    if skill.lower() in resume_lower
                ]

                col1, col2 = st.columns(2)

                with col1:
                    st.metric(
                        "Words in Resume",
                        len(resume_text.split())
                    )

                with col2:
                    st.metric(
                        "Skills Detected",
                        len(found_skills)
                    )

                st.markdown("### 💡 Skills Found")

                if found_skills:
                    st.write(", ".join(found_skills))
                else:
                    st.warning("No matching skills detected.")

                st.markdown("---")
                st.subheader("📝 Resume Improvement Suggestions")

                suggestions = []

                if len(resume_text.split()) < 150:
                    suggestions.append(
                        "Add more relevant details about your education and experience."
                    )

                if "education" not in resume_lower:
                    suggestions.append(
                        "Add an Education section."
                    )

                if "projects" not in resume_lower:
                    suggestions.append(
                        "Include your academic or personal projects."
                    )

                if "experience" not in resume_lower:
                    suggestions.append(
                        "Add internship or work experience if available."
                    )

                if "skills" not in resume_lower:
                    suggestions.append(
                        "Create a dedicated Skills section."
                    )

                if not suggestions:
                    suggestions.append(
                        "Your resume contains the basic sections checked. "
                        "Review formatting and customize it for each job."
                    )

                for suggestion in suggestions:
                    st.write("✅", suggestion)

                st.caption(
                    "Note: This is a basic keyword-based resume analyzer, "
                    "not an advanced AI resume-scoring model."
                )

        except Exception as error:
            st.error(f"Unable to analyze this file: {error}")


elif page == "Career Recommendation":

    st.title("💼 Career Recommendation Engine")
    st.write("Discover career paths based on your interests and skills.")

    st.markdown("---")

    st.subheader("🎯 Tell Us About Yourself")

    col1, col2 = st.columns(2)

    with col1:
        student_name = st.text_input(
            "Student Name",
            key="career_name"
        )

        interests = st.multiselect(
            "Select Your Interests",
            [
                "Programming",
                "Technology",
                "Designing",
                "Business",
                "Finance",
                "Healthcare",
                "Research",
                "Teaching",
                "Communication",
                "Data Analysis"
            ]
        )

    with col2:
        skills = st.multiselect(
            "Select Your Skills",
            [
                "Python",
                "Java",
                "Problem Solving",
                "Communication",
                "Creativity",
                "Leadership",
                "Mathematics",
                "Analytical Thinking",
                "Management",
                "Writing"
            ]
        )

        favourite_subject = st.selectbox(
            "Favourite Subject",
            [
                "Computer Science",
                "Mathematics",
                "Business Studies",
                "Physics",
                "Biology",
                "Commerce",
                "English",
                "Arts"
            ]
        )

    st.markdown("---")

    if st.button("Recommend My Career", use_container_width=True):

        if not student_name.strip():
            st.warning("Please enter your name.")

        elif not interests and not skills:
            st.warning("Please select at least one interest or skill.")

        else:
            career_scores = {
                "Software Developer": 0,
                "Data Scientist": 0,
                "UI/UX Designer": 0,
                "Business Analyst": 0,
                "Digital Marketer": 0,
                "Financial Analyst": 0,
                "Teacher / Educator": 0,
                "Healthcare Professional": 0
            }

            # Interest-based scoring
            interest_mapping = {
                "Programming": ["Software Developer", "Data Scientist"],
                "Technology": ["Software Developer", "Data Scientist"],
                "Designing": ["UI/UX Designer"],
                "Business": ["Business Analyst", "Digital Marketer"],
                "Finance": ["Financial Analyst"],
                "Healthcare": ["Healthcare Professional"],
                "Research": ["Data Scientist", "Healthcare Professional"],
                "Teaching": ["Teacher / Educator"],
                "Communication": ["Digital Marketer", "Teacher / Educator"],
                "Data Analysis": ["Data Scientist", "Business Analyst",
                                  "Financial Analyst"]
            }

            for interest in interests:
                for career in interest_mapping.get(interest, []):
                    career_scores[career] += 2

            # Skill-based scoring
            skill_mapping = {
                "Python": ["Software Developer", "Data Scientist"],
                "Java": ["Software Developer"],
                "Problem Solving": ["Software Developer", "Business Analyst"],
                "Communication": ["Digital Marketer", "Teacher / Educator"],
                "Creativity": ["UI/UX Designer", "Digital Marketer"],
                "Leadership": ["Business Analyst", "Teacher / Educator"],
                "Mathematics": ["Data Scientist", "Financial Analyst"],
                "Analytical Thinking": ["Data Scientist", "Business Analyst"],
                "Management": ["Business Analyst", "Financial Analyst"],
                "Writing": ["Digital Marketer", "Teacher / Educator"]
            }

            for skill in skills:
                for career in skill_mapping.get(skill, []):
                    career_scores[career] += 1

            # Subject-based scoring
            subject_mapping = {
                "Computer Science": ["Software Developer", "Data Scientist"],
                "Mathematics": ["Data Scientist", "Financial Analyst"],
                "Business Studies": ["Business Analyst", "Digital Marketer"],
                "Physics": ["Software Developer", "Data Scientist"],
                "Biology": ["Healthcare Professional"],
                "Commerce": ["Financial Analyst", "Business Analyst"],
                "English": ["Teacher / Educator", "Digital Marketer"],
                "Arts": ["UI/UX Designer", "Digital Marketer"]
            }

            for career in subject_mapping.get(favourite_subject, []):
                career_scores[career] += 2

            ranked_careers = sorted(
                career_scores.items(),
                key=lambda item: item[1],
                reverse=True
            )

            st.markdown("---")
            st.subheader(f"🌟 Career Recommendations for {student_name}")

            for rank, (career, score) in enumerate(ranked_careers[:3], 1):

                if score > 0:
                    st.markdown(f"### {rank}. {career}")
                    st.progress(min(score / 10, 1.0))
                    st.write(f"**Matching score:** {score} points")

            st.info(
                "These recommendations are based on a demo rule-based "
                "matching system. They are suggestions, not guaranteed "
                "career predictions."
            )


elif page == "Learning Path":

    st.title("📚 Personalized Learning Path Generator")
    st.write("Create a learning roadmap based on your goals and skill level.")

    st.markdown("---")

    st.subheader("🎯 Learning Preferences")

    col1, col2 = st.columns(2)

    with col1:
        student_name = st.text_input(
            "Student Name",
            key="learning_name"
        )

        subject = st.selectbox(
            "Choose Your Learning Subject",
            [
                "Python Programming",
                "Java Programming",
                "Web Development",
                "Data Science",
                "Machine Learning",
                "Artificial Intelligence",
                "Database Management",
                "Cyber Security"
            ]
        )

    with col2:
        skill_level = st.selectbox(
            "Current Skill Level",
            ["Beginner", "Intermediate", "Advanced"]
        )

        duration = st.selectbox(
            "Learning Duration",
            ["2 Weeks", "4 Weeks", "8 Weeks", "12 Weeks"]
        )

    goal = st.text_area(
        "What is your learning goal?",
        placeholder="Example: I want to become a Python developer..."
    )

    st.markdown("---")

    if st.button("Generate My Learning Path", use_container_width=True):

        if not student_name.strip():
            st.warning("Please enter your name.")

        elif not goal.strip():
            st.warning("Please enter your learning goal.")

        else:

            learning_paths = {
                "Python Programming": [
                    "Python Basics and Syntax",
                    "Variables, Data Types and Operators",
                    "Conditional Statements and Loops",
                    "Functions and Modules",
                    "Lists, Tuples, Sets and Dictionaries",
                    "Object-Oriented Programming",
                    "File Handling and Exception Handling",
                    "Build a Python Mini Project"
                ],

                "Java Programming": [
                    "Java Basics and Syntax",
                    "Variables and Data Types",
                    "Conditional Statements and Loops",
                    "Arrays and Strings",
                    "Methods and Classes",
                    "Object-Oriented Programming",
                    "Exception Handling",
                    "Build a Java Project"
                ],

                "Web Development": [
                    "Introduction to HTML",
                    "CSS Fundamentals",
                    "Responsive Web Design",
                    "JavaScript Basics",
                    "DOM Manipulation",
                    "Frontend Development",
                    "Backend Fundamentals",
                    "Build a Website"
                ],

                "Data Science": [
                    "Introduction to Data Science",
                    "Python for Data Science",
                    "NumPy Fundamentals",
                    "Pandas for Data Analysis",
                    "Data Cleaning",
                    "Data Visualization",
                    "Exploratory Data Analysis",
                    "Build a Data Analysis Project"
                ],

                "Machine Learning": [
                    "Introduction to Machine Learning",
                    "Python and Required Libraries",
                    "Data Preprocessing",
                    "Supervised Learning",
                    "Unsupervised Learning",
                    "Model Training and Evaluation",
                    "Model Optimization",
                    "Build a Machine Learning Project"
                ],

                "Artificial Intelligence": [
                    "Introduction to Artificial Intelligence",
                    "Python Programming",
                    "Mathematics for AI",
                    "Introduction to Machine Learning",
                    "Neural Networks",
                    "Natural Language Processing",
                    "Deep Learning Fundamentals",
                    "Build an AI Project"
                ],

                "Database Management": [
                    "Introduction to Databases",
                    "Database Concepts",
                    "SQL Fundamentals",
                    "SELECT, INSERT, UPDATE and DELETE",
                    "Joins and Subqueries",
                    "Database Design",
                    "Normalization",
                    "Build a Database Project"
                ],

                "Cyber Security": [
                    "Introduction to Cyber Security",
                    "Networking Fundamentals",
                    "Operating System Basics",
                    "Security Principles",
                    "Cryptography Fundamentals",
                    "Web Security Basics",
                    "Ethical Hacking Concepts",
                    "Build a Safe Security Lab Project"
                ]
            }

            topics = learning_paths[subject]

            if skill_level == "Beginner":
                topics = topics
            elif skill_level == "Intermediate":
                topics = topics[2:]
            else:
                topics = topics[4:]

            duration_weeks = int(duration.split()[0])

            st.markdown("---")
            st.subheader(f"🚀 Learning Roadmap for {student_name}")

            st.write(f"**Subject:** {subject}")
            st.write(f"**Skill Level:** {skill_level}")
            st.write(f"**Duration:** {duration}")
            st.write(f"**Goal:** {goal}")

            st.markdown("### 📖 Your Learning Plan")

            for index, topic in enumerate(topics):

                week = (index * duration_weeks // len(topics)) + 1

                with st.expander(f"Week {week}: {topic}"):
                    st.write(f"Study **{topic}** and practice related exercises.")
                    st.checkbox(
                        f"Mark {topic} as completed",
                        key=f"learning_{subject}_{index}"
                    )

            st.success("Your learning roadmap has been generated!")

            st.info(
                "This is a predefined learning roadmap based on your "
                "selected subject and skill level, not an AI-generated plan."
            )


elif page == "Interview Preparation":

    st.title("🎤 AI Interview Preparation Assistant")
    st.write("Practice interview questions and improve your confidence.")

    st.markdown("---")

    st.subheader("🎯 Interview Settings")

    col1, col2 = st.columns(2)

    with col1:
        student_name = st.text_input(
            "Student Name",
            key="interview_name"
        )

        interview_type = st.selectbox(
            "Interview Category",
            [
                "HR Interview",
                "Technical Interview",
                "Python Interview",
                "Java Interview",
                "Data Science Interview"
            ]
        )

    with col2:
        difficulty = st.selectbox(
            "Difficulty Level",
            ["Beginner", "Intermediate", "Advanced"]
        )

    questions = {
        "HR Interview": [
            "Tell me about yourself.",
            "What are your strengths and weaknesses?",
            "Why should we hire you?",
            "Where do you see yourself in five years?",
            "Why do you want to join our company?"
        ],

        "Technical Interview": [
            "Explain the difference between a compiler and an interpreter.",
            "What is object-oriented programming?",
            "What is the difference between SQL and NoSQL?",
            "Explain the concept of data structures.",
            "What is an API?"
        ],

        "Python Interview": [
            "What are Python's main features?",
            "What is the difference between a list and a tuple?",
            "What are Python functions?",
            "Explain inheritance in Python.",
            "What is exception handling?"
        ],

        "Java Interview": [
            "What are the main features of Java?",
            "Explain JVM, JRE and JDK.",
            "What is inheritance in Java?",
            "What is method overloading?",
            "What is the difference between an interface and an abstract class?"
        ],

        "Data Science Interview": [
            "What is Data Science?",
            "Explain supervised and unsupervised learning.",
            "What is data preprocessing?",
            "What is overfitting in machine learning?",
            "What is the difference between classification and regression?"
        ]
    }

    st.markdown("---")

    st.subheader("📝 Interview Questions")

    selected_questions = questions[interview_type]

    if difficulty == "Beginner":
        selected_questions = selected_questions[:3]
    elif difficulty == "Intermediate":
        selected_questions = selected_questions[:4]

    answers = []

    for index, question in enumerate(selected_questions):

        st.markdown(f"**Question {index + 1}: {question}**")

        answer = st.text_area(
            "Your Answer",
            key=f"interview_answer_{index}",
            placeholder="Type your answer here...",
            height=100
        )

        answers.append(answer)

    st.markdown("---")

    if st.button("Submit Interview Answers", use_container_width=True):

        if not student_name.strip():
            st.warning("Please enter your name.")

        elif not any(answer.strip() for answer in answers):
            st.warning("Please answer at least one question.")

        else:
            st.subheader("📊 Interview Feedback")

            answered_count = sum(
                1 for answer in answers if answer.strip()
            )

            total_words = sum(
                len(answer.split())
                for answer in answers if answer.strip()
            )

            st.metric("Questions Answered", f"{answered_count}/{len(answers)}")
            st.metric("Total Words", total_words)

            for index, answer in enumerate(answers):

                if answer.strip():

                    word_count = len(answer.split())

                    st.markdown(
                        f"### Question {index + 1} Feedback"
                    )

                    if word_count < 10:
                        st.warning(
                            "Your answer is very short. "
                            "Try explaining your points in more detail."
                        )

                    elif word_count < 30:
                        st.info(
                            "Good attempt! Add examples to make "
                            "your answer stronger."
                        )

                    else:
                        st.success(
                            "Good answer length! Review clarity, "
                            "relevance and structure."
                        )

            st.success("Interview practice completed!")

            st.info(
                "This is a basic answer-length feedback system. "
                "It does not evaluate technical correctness or use "
                "a trained AI interview model."
            )
