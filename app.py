import streamlit as st

st.set_page_config(
    page_title="Phishing Awareness Training",
    page_icon="🛡️",
    layout="wide"
)

st.title("🛡️ Phishing Awareness Training")
st.write("Learn how to identify phishing attacks and protect yourself online.")

st.sidebar.title("Learning Menu")
page = st.sidebar.radio(
    "Choose a section:",
    [
        "Home",
        "What is Phishing?",
        "Types of Phishing",
        "Warning Signs",
        "Example Analysis",
        "Prevention Tips",
        "Knowledge Quiz"
    ]
)

if page == "Home":
    st.header("Welcome to Cyber Security Awareness!")
    st.write("""
    Phishing is one of the most common cybersecurity threats.
    Attackers use deceptive messages to trick people into sharing
    sensitive information or taking unsafe actions.

    This training portal will help you:
    - Understand phishing attacks.
    - Recognize suspicious emails and messages.
    - Identify social engineering techniques.
    - Learn safe online practices.
    - Test your knowledge with a quiz.
    """)
    st.success("Stay alert. Think before you click!")

elif page == "What is Phishing?":
    st.header("What is Phishing?")
    st.write("""
    Phishing is a cyberattack in which someone pretends to be a
    trusted person or organization to trick users into revealing
    private information.

    Examples of information attackers may try to obtain:
    - Passwords
    - Banking information
    - Personal details
    - Account verification codes
    """)
    st.info("Remember: A message that looks official is not always genuine.")

elif page == "Types of Phishing":
    st.header("Common Types of Phishing")

    types = {
        "Email Phishing": "Fraudulent emails pretending to come from trusted organizations.",
        "Spear Phishing": "Targeted deceptive messages designed for a particular person or group.",
        "Smishing": "Phishing attempts sent through SMS or text messages.",
        "Vishing": "Fraudulent phone calls intended to obtain private information.",
        "Clone Phishing": "A deceptive copy of a legitimate message with altered content."
    }

    for name, description in types.items():
        with st.expander(name):
            st.write(description)

elif page == "Warning Signs":
    st.header("How to Recognize Phishing")

    signs = [
        "Unexpected messages asking for personal information.",
        "Urgent threats or pressure to act immediately.",
        "Unknown or suspicious sender addresses.",
        "Unexpected attachments.",
        "Spelling and grammar mistakes.",
        "Requests for passwords or verification codes.",
        "Links that do not match the claimed organization."
    ]

    for sign in signs:
        st.write("⚠️", sign)

elif page == "Example Analysis":
    st.header("Analyze a Suspicious Message")

    st.warning("Educational example only. No real links or login pages are used.")

    st.subheader("Sample Message")

    st.code("""
    Subject: Urgent Account Warning!

    Dear User,

    Your account requires immediate verification.
    Please provide your password and verification code
    to avoid account suspension.

    Regards,
    Account Support Team
    """)

    st.subheader("What are the warning signs?")

    st.write("""
    1. The message creates unnecessary urgency.
    2. It asks for a password and verification code.
    3. It does not identify the recipient properly.
    4. The sender's identity has not been verified.
    """)

    st.error("Never share your password or verification codes through messages.")

elif page == "Prevention Tips":
    st.header("How to Stay Safe Online")

    tips = [
        "Use strong and unique passwords.",
        "Enable multi-factor authentication.",
        "Verify the sender before responding.",
        "Avoid opening unexpected attachments.",
        "Check website addresses carefully.",
        "Never share passwords or verification codes.",
        "Report suspicious messages.",
        "Keep your software updated."
    ]

    for tip in tips:
        st.write("✅", tip)

    st.success("Think carefully before clicking or sharing information.")

elif page == "Knowledge Quiz":
    st.header("Test Your Knowledge!")
    st.write("Answer these questions to check what you have learned.")

    questions = [
        {
            "question": "1. What is phishing?",
            "options": [
                "A computer programming language",
                "A deceptive attempt to steal sensitive information",
                "A type of computer hardware"
            ],
            "answer": "A deceptive attempt to steal sensitive information"
        },
        {
            "question": "2. What should you do with a suspicious email?",
            "options": [
                "Click every link",
                "Share your password",
                "Verify the sender and report it"
            ],
            "answer": "Verify the sender and report it"
        },
        {
            "question": "3. What is Smishing?",
            "options": [
                "Phishing through text messages",
                "Phishing through phone calls",
                "A software update"
            ],
            "answer": "Phishing through text messages"
        },
        {
            "question": "4. Should you share your verification code?",
            "options": [
                "Yes, with anyone who asks",
                "No, never share it through messages",
                "Only with unknown callers"
            ],
            "answer": "No, never share it through messages"
        },
        {
            "question": "5. What is a warning sign of phishing?",
            "options": [
                "Unexpected urgency",
                "A regular software update from a verified source",
                "A familiar offline activity"
            ],
            "answer": "Unexpected urgency"
        }
    ]

    with st.form("quiz_form"):
        answers = []

        for q in questions:
            st.write("**" + q["question"] + "**")
            selected = st.radio(
                "Choose your answer:",
                q["options"],
                key=q["question"]
            )
            answers.append(selected)

        submitted = st.form_submit_button("Submit Quiz")

    if submitted:
        score = 0

        for i, q in enumerate(questions):
            if answers[i] == q["answer"]:
                score += 1

        st.subheader("Your Results")
        st.write(f"Your score: {score} / {len(questions)}")

        if score == 5:
            st.success("Excellent! You understand phishing awareness.")
        elif score >= 3:
            st.info("Good effort! Review the topics you missed.")
        else:
            st.warning("Keep learning and try the quiz again.")

        st.progress(score / len(questions))
