import streamlit as st

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Areendra's Personal Profile",
    page_icon="👩‍💻",
    layout="wide"
)

# ==========================================
# SIDEBAR
# ==========================================

st.sidebar.title("📌 Navigation")

menu = st.sidebar.radio(
    "Choose a section:",
    ["Home", "Interactive Activity"]
)

# ==========================================
# HOME / PROFILE SECTION
# ==========================================

if menu == "Home":

    st.title("👩‍💻 Welcome to My Personal Profile")

    st.header("About Me")

    # Create two columns
    col1, col2 = st.columns([1, 2])

    with col1:
        # Profile visual
        st.image(
            "areen pic.jpeg",
            width=200
        )

    with col2:
        st.subheader("Hi! I'm Areendraa Dev A/L R Gunasager 👋")

        st.write(
            "I am a Diploma in Information Technology student "
            "at Politeknik Tuanku Syed Sirajuddin (PTSS)."
        )

        st.write("🎓 **Field of Study:** Information Technology")

        st.write("💻 **Interest:** Software and Web Development")

        st.write("🎨 **Hobby:** Designing UI and exploring technology")

        st.write(
            "🌟 My goal is to improve my programming skills "
            "and develop useful applications."
        )

    st.divider()

    st.subheader("✨ My Skills")

    skill1, skill2, skill3 = st.columns(3)

    with skill1:
        st.write("💻 Programming")

    with skill2:
        st.write("🌐 Web Development")

    with skill3:
        st.write("🎨 UI/UX Design")


# ==========================================
# INTERACTIVE SECTION
# ==========================================

elif menu == "Interactive Activity":

    st.title("🎮 Interactive Activity")

    st.write(
        "Enter your information below and interact with the application!"
    )

    # ======================================
    # INPUT 1: TEXT INPUT
    # ======================================

    name = st.text_input(
        "Enter your name:"
    )

    # ======================================
    # INPUT 2: SELECTBOX
    # ======================================

    activity = st.selectbox(
        "Choose your favourite activity:",
        [
            "Programming",
            "Web Development",
            "UI/UX Design",
            "Gaming",
            "Watching Movies"
        ]
    )

    # ======================================
    # INPUT 3: SLIDER
    # ======================================

    confidence = st.slider(
        "How confident are you in programming?",
        0,
        100,
        50
    )

    # ======================================
    # BUTTON
    # ======================================

    if st.button("✨ Submit"):

        if name == "":
            st.warning("Please enter your name first.")

        else:
            st.success(
                f"Hello {name}! 👋"
            )

            st.write(
                f"Your favourite activity is **{activity}**."
            )

            st.write(
                f"Your programming confidence level is "
                f"**{confidence}%**."
            )

            # Logic based on slider value

            if confidence >= 80:

                st.balloons()

                st.success(
                    "Excellent! You have a high level of confidence "
                    "in programming. Keep improving your skills! 🚀"
                )

            elif confidence >= 50:

                st.info(
                    "Good job! You have a moderate confidence level. "
                    "Keep practising to become better! 💪"
                )

            else:

                st.warning(
                    "Don't worry! Keep learning and practising. "
                    "You can improve your programming skills! 🌱"
                )