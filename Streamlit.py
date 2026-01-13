import streamlit as st
import random

# Page config
st.set_page_config(
    page_title="Guess Game",
    page_icon="🎯",
    layout="centered"
)

# Custom CSS
st.markdown("""
<style>
.main {
    background-color: #f5f7fa;
}
.title {
    text-align:center;
    font-size:40px;
    color:#4CAF50;
    font-weight:bold;
}
.box {
    background:#ffffff;
    padding:20px;
    border-radius:15px;
    box-shadow:0px 0px 10px #ccc;
}
</style>
""", unsafe_allow_html=True)

# Initialize session
if "number" not in st.session_state:
    st.session_state.number = random.randint(1,100)
    st.session_state.attempts = 0
    st.session_state.game_over = False

# Title
st.markdown('<div class="title">🎯 Golu vs Computer</div>', unsafe_allow_html=True)

st.markdown('<div class="box">', unsafe_allow_html=True)

st.write("### 🔢 Guess a number between 1 to 100")

guess = st.slider("Select your number", 1, 100)

col1, col2 = st.columns(2)

with col1:
    if st.button("🎲 Guess", use_container_width=True) and not st.session_state.game_over:
        st.session_state.attempts += 1

        if guess < st.session_state.number:
            st.error("⬇ Too Low!")
        elif guess > st.session_state.number:
            st.error("⬆ Too High!")
        else:
            st.success(
                f"🎉 **Golu Wins!**\n\n🔁 Attempts: {st.session_state.attempts}"
            )
            st.balloons()
            st.session_state.game_over = True

with col2:
    if st.button("🔄 Restart", use_container_width=True):
        st.session_state.number = random.randint(1,100)
        st.session_state.attempts = 0
        st.session_state.game_over = False
        st.experimental_rerun()

# Progress bar
progress = min(st.session_state.attempts * 10, 100)
st.progress(progress)

st.write(f"💡 Attempts: **{st.session_state.attempts}**")

st.markdown('</div>', unsafe_allow_html=True)
