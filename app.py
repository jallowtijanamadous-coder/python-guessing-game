import streamlit as st

st.set_page_config(page_title="Gambling Game", page_icon="🎮")

if "stage" not in st.session_state:
    st.session_state.stage = 1

st.title("🎮 HOW GOOD ARE YOU AT GAMBLING?")
st.subheader("LET'S SEE IT TOGETHER!")
st.write("Choose the correct options to win the game!")

# QUESTION 1
if st.session_state.stage == 1:

    with st.form("question1"):
        choice1 = st.radio(
            "Choose between orange and red:",
            ["Orange", "Red"]
        )

        submit1 = st.form_submit_button("Submit Answer 1")

    if submit1:
        if choice1 == "Orange":
            st.success("You pass!")
            st.session_state.stage = 2
            st.rerun()
        else:
            st.error("You fail!")


# QUESTION 2
elif st.session_state.stage == 2:

    with st.form("question2"):
        choice2 = st.radio(
            "Choose one:",
            ["Food", "House", "Car"]
        )

        submit2 = st.form_submit_button("Submit Answer 2")

    if submit2:
        if choice2 == "House":
            st.success("You pass! You are lucky!")
            st.session_state.stage = 3
            st.rerun()
        else:
            st.error("You fail!")


# QUESTION 3
elif st.session_state.stage == 3:

    with st.form("question3"):
        choice3 = st.radio(
            "Choose one:",
            ["Me", "You", "We", "Them"]
        )

        submit3 = st.form_submit_button("Submit Final Answer")

    if submit3:
        if choice3 == "We":
            st.balloons()
            st.success("YOU WON! CONGRATULATIONS! 🎊")
            st.session_state.stage = 4
        else:
            st.error("You fail! Good try!")


# WINNING SCREEN
elif st.session_state.stage == 4:
    st.title("🏆 YOU WON!")
    st.balloons()

# RESTART
if st.button("🔄 Restart Game"):
    st.session_state.stage = 1
    st.rerun()