import utils.transport
import utils.session
import streamlit as st
import random

# ------------------- #
# 🎯 Utility Functions
# ------------------- #

def fetch_motivational_quote():
    """Returns an inspiring motivational quote (including Rumi & Shams Tabrizi)."""
    quotes = [
        "🌟 'Don’t grieve. Anything you lose comes round in another form.' — Rumi",
        "🔥 'When the soul lies down in that grass, the world is too full to talk about.' — Rumi",
        "🚀 'Do not be satisfied with the stories that come before you. Unfold your own myth!' — Rumi",
        "💡 'If the light is in your heart, you will find your way home.' — Rumi",
        "💪 'Be like a tree and let the dead leaves drop.' — Rumi",
        "🌈 'Try not to resist the changes that come your way. Instead, let life live through you.' — Shams Tabrizi",
        "🎭 'You were born with wings, why prefer to crawl through life?' — Rumi",
        "⚡ 'It is in the darkest moments that we find the brightest light.' — Shams Tabrizi",
    ]
    return random.choice(quotes)

def validate_quiz_answer(user_selection):
    """Checks if the user’s quiz answer is correct."""
    correct_choice = "🚀 Learn from mistakes and try again"
    return user_selection == correct_choice

def record_daily_progress(reflection):
    """Saves the user's daily growth reflections."""
    if "progress_log" not in st.session_state:
        st.session_state.progress_log = []
    if reflection:
        st.session_state.progress_log.append(reflection)

# ------------------------ #
# 🎮 UI Components (Views)
# ------------------------ #

def display_welcome_section():
    """Displays the welcome message with a playful intro."""
    st.title("🌱 The Growth Mindset Quest!")
    st.subheader("🚀 Are you ready to level up your mindset & unlock your potential?")

    # User Name Input
    user_name = st.text_input("👤 What’s your name, brave explorer?")
    if user_name:
        st.write(f"🔥 {user_name}, your journey to greatness starts now! Keep going! 💪")

    return user_name

def display_motivation_section():
    """Displays a mystical motivational quote from Rumi or Shams Tabrizi."""
    st.subheader("💡 Need Some Wisdom?")
    if st.button("✨ Inspire Me!"):
        st.success(fetch_motivational_quote())

def display_quiz_section():
    """Tests the user's growth mindset with a fun, interactive quiz."""
    st.subheader("🧠 The Growth Challenge")
    question = "How should you respond to failure?"
    options = [
        "😢 Give up and stop trying",
        "🚀 Learn from mistakes and try again",
        "😠 Blame others for the failure",
    ]
    selected_answer = st.radio("🎯 Choose the right path:", options)

    if st.button("✅ Check My Answer"):
        if validate_quiz_answer(selected_answer):
            st.success("🎉 Boom! That’s the growth mindset! Keep leveling up! 🚀")
        else:
            st.error("❌ Oops! Growth is about learning and pushing forward. Try again!")

def display_reflection_section():
    """Allows users to set goals, write reflections, and track progress."""
    st.subheader("📅 Your Personal Growth Log")

    # Set Daily Goal
    daily_goal = st.text_input("🎯 What's your personal goal for today?")

    # Write Reflection
    daily_reflection = st.text_area("📝 What lesson did you learn today?")

    if st.button("💾 Save My Progress"):
        record_daily_progress(daily_reflection)
        st.success("✅ Progress saved! You're getting stronger every day! 💡")

    # Display Past Reflections
    if "progress_log" in st.session_state and st.session_state.progress_log:
        st.subheader("📜 Your Wisdom Journal")
        for index, entry in enumerate(st.session_state.progress_log[::-1]):
            st.write(f"📌 **Day {index+1}:** {entry}")

# ------------------------ #
# 🚀 Streamlit UI Execution
# ------------------------ #

# Render Components
user_name = display_welcome_section()
display_motivation_section()
display_quiz_section()
display_reflection_section()

# Footer Message
st.write("💪 Growth is not a destination, it’s a way of living. Keep evolving! 🌟")
