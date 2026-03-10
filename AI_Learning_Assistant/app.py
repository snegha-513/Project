import streamlit as st
import base64

from utils.llm_service import generate_response
from utils.file_handler import extract_text
from utils.history_manager import save_history, get_history
from utils.feedback_manager import save_feedback
from utils.voice_input import get_voice_input


# ---------------- THEME STATE ----------------
if "dark_mode" not in st.session_state:
    st.session_state.dark_mode = False


# ---------------- BACKGROUND ----------------
def set_bg(img):
    with open(img, "rb") as f:
        data = base64.b64encode(f.read()).decode()
    st.markdown(
        f"""
        <style>
        .stApp {{
            background-image: url("data:image/jpg;base64,{data}");
            background-size: cover;
        }}
        </style>
        """,
        unsafe_allow_html=True
    )


# ---------------- THEME TOGGLE ----------------
st.sidebar.markdown("### 🌗 Theme Mode")
st.session_state.dark_mode = st.sidebar.toggle(
    "🌙 Dark Mode",
    value=st.session_state.dark_mode
)


# ---------------- REAL DARK / LIGHT THEME ----------------
def apply_theme():
    if st.session_state.dark_mode:
        st.markdown("""
        <style>

        body, p, span, label {
            color: white !important;
        }

        h1, h2, h3, h4, h5, h6 {
            color: #ffffff !important;
        }

        .block-container {
            background: rgba(0,0,0,0.45);
            padding: 2rem;
            border-radius: 15px;
            backdrop-filter: blur(6px);
        }

        .stTextInput input {
            background-color: rgba(40,40,40,0.8) !important;
            color: white !important;
        }

        textarea {
            background-color: rgba(40,40,40,0.8) !important;
            color: white !important;
        }

        .stButton button {
            background-color: rgba(60,60,60,0.8);
            color: white;
        }

        section[data-testid="stSidebar"] {
            background-color: rgba(20,20,20,0.6);
            backdrop-filter: blur(10px);
        }

        </style>
        """, unsafe_allow_html=True)

    else:
        st.markdown("""
        <style>
        .block-container {
            background: rgba(255,255,255,0.4);
            padding: 2rem;
            border-radius: 15px;
            backdrop-filter: blur(6px);
        }
        </style>
        """, unsafe_allow_html=True)


# APPLY BACKGROUND ALWAYS
set_bg("assets/background.jpg")

# APPLY THEME
apply_theme()


# ---------------- TITLE ----------------
st.title("🤖 AI-Powered Intelligent Learning Assistant")

menu = [
    "🏠 Home",
    "🔍 Chat Tutor",
    "💡 Concept Explanation",
    "📄 Summarizer",
    "📝 Quiz Generator",
    "🗣 Voice Search",
    "📑 Learning History"
]

choice = st.sidebar.radio("📌 Select Feature", menu)


# ---------------- HOME ----------------
if choice == "🏠 Home":
    st.write("### Using Generative Language Models")
    st.header("Welcome 👋")
    st.write("""
    This assistant can:
    - 🗣 Answer questions
    - 💡 Explain concepts
    - 📄 Summarize notes or PDFs
    - 📝 Generate quizzes
    """)


# ---------------- CHAT ----------------
elif choice == "🔍 Chat Tutor":
    st.header("🔍 Chat Tutor")
    q = st.text_input("Ask your question")
    if st.button("Get Answer") and q:
        prompt = f"You are a friendly AI tutor. Explain clearly for students:\n{q}"
        ans = generate_response(prompt)
        save_history({"Chat": q})
        st.success(ans)


# ---------------- CONCEPT ----------------
elif choice == "💡 Concept Explanation":
    st.header("💡 Concept Explanation")
    topic = st.text_input("Enter Topic:")
    level = st.selectbox("Level", ["Beginner", "Intermediate", "Advanced"])
    if st.button("Explain") and topic:
        prompt = f"Explain the concept '{topic}' for {level} level students with simple example."
        st.info(generate_response(prompt))


# ---------------- SUMMARIZER ----------------
elif choice == "📄 Summarizer":
    st.header("📄 Summarizer")
    file = st.file_uploader("Upload PDF / TXT / DOCX", type=["pdf", "txt", "docx"])
    if file:
        text = extract_text(file)
        if st.button("Generate Summary"):
            prompt = f"Summarize the following content in bullet points for easy learning:\n{text}"
            st.success(generate_response(prompt))


# ---------------- QUIZ ----------------
elif choice == "📝 Quiz Generator":
    st.header("📝 Quiz Generator")
    topic = st.text_input("Topic:")
    count = st.slider("No. of Questions:", 3, 20, 5)
    qtype = st.selectbox("Type:", ["MCQ", "True/False", "Flashcards"])
    if st.button("Generate Quiz") and topic:
        prompt = f"Generate {count} {qtype} questions with answers from the topic '{topic}'."
        st.info(generate_response(prompt))


# ---------------- VOICE SEARCH ----------------
elif choice == "🗣 Voice Search":
    st.header("🗣 Voice Search")
    if st.button("Start Speaking"):
        with st.spinner("Listening..."):
            text = get_voice_input()

        st.write("🗣 You said:", text)

        if "Sorry" not in text and "Error" not in text:
            prompt = f"Answer this student question clearly:\n{text}"
            st.success(generate_response(prompt))
        else:
            st.warning(text)


# ---------------- HISTORY ----------------
elif choice == "📑 Learning History":
    st.header("📑 Learning History")
    for h in get_history():
        st.write(h)


# ---------------- FEEDBACK ----------------
col1, col2 = st.columns(2)
with col1:
    if st.button("👍 Helpful"):
        save_feedback("like")
with col2:
    if st.button("👎 Not Helpful"):
        save_feedback("dislike")
