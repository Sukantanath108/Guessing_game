import streamlit as st
import random


st.set_page_config(page_title="Number Guessing Game", page_icon="🎯")
st.title("Number Guessing Game")
st.markdown("### Guess a number between 0 and 100!")
st.markdown("---")


if 'target' not in st.session_state:
    st.session_state.target = random.randint(0, 100)
if 'guesses' not in st.session_state:
    st.session_state.guesses = []
if 'game_over' not in st.session_state:
    st.session_state.game_over = False
if 'game_won' not in st.session_state:
    st.session_state.game_won = False



def check_divisibility(target):

    if target % 2 == 0 or target % 3 == 0 or target % 5 == 0:
        return "Hint: The target number is divisible by 2, 3 or 5"
    else:
        return "Hint: The target number is not divisible by 2, 3 or 5"


def check_range(target):

    if 0 <= target <= 25:
        return "The number is within first quarter (0-25)"
    elif 26 <= target <= 50:
        return "The number is within second quarter (26-50)"
    elif 51 <= target <= 75:
        return "The number is within third quarter (51-75)"
    else:
        return "The number is in the fourth quarter (76-100)"



max_guesses = 5
attempts_left = max_guesses - len(st.session_state.guesses)


col1, col2, col3 = st.columns(3)
with col1:
    st.metric("Attempts Made", len(st.session_state.guesses))
with col2:
    st.metric("Attempts Left", attempts_left)
with col3:
    st.metric("Max Attempts", max_guesses)


if not st.session_state.game_over and attempts_left > 0:
    st.markdown("### Make your guess:")


    user_guess = st.number_input(
        "Enter a number between 0 and 100:",
        min_value=0,
        max_value=100,
        step=1,
        key="guess_input"
    )


    if st.button("Submit Guess", type="primary"):

        st.session_state.guesses.append(user_guess)


        if user_guess == st.session_state.target:
            st.session_state.game_won = True
            st.session_state.game_over = True
        elif len(st.session_state.guesses) >= max_guesses:
            st.session_state.game_over = True


if st.session_state.guesses:
    st.markdown("### Game Progress:")

    for i, guess in enumerate(st.session_state.guesses, 1):
        if guess == st.session_state.target:
            st.success(f"🎉 Guess #{i}: {guess} - CORRECT! You won!")
        else:

            with st.expander(f"❌ Guess #{i}: {guess} - Wrong (click for hints)"):
                st.info(check_divisibility(st.session_state.target))
                st.info(check_range(st.session_state.target))


if st.session_state.game_over:
    st.markdown("---")
    if st.session_state.game_won:
        st.balloons()  # Celebration animation!
        st.success(f"**Congratulations! You guessed the number {st.session_state.target} correctly!**")
        st.success(f"You won in {len(st.session_state.guesses)} attempts!")
    else:
        st.error(f"😞 **Game Over!** You've used all {max_guesses} attempts.")
        st.error(f"The correct number was: **{st.session_state.target}**")
        st.info("Better luck next time!")


if st.session_state.game_over or len(st.session_state.guesses) > 0:
    st.markdown("---")
    if st.button("🔄 Play Again", type="secondary"):

        st.session_state.target = random.randint(0, 100)
        st.session_state.guesses = []
        st.session_state.game_over = False
        st.session_state.game_won = False
        st.rerun()


with st.sidebar:
    st.markdown("## 📋 Game Rules")
    st.markdown("""
    1. **Guess a number between 0-100**
    2. **You have 5 attempts maximum**
    3. **After each wrong guess, you get hints:**
       - Whether the target is divisible by 2, 3, or 5
       - Which quarter of 100 the target falls into
    4. **Win by guessing correctly before 5 attempts!**
    """)

    st.markdown("## 🎯 Current Target Info")
    if st.session_state.game_over:
        st.markdown(f"**Target was:** {st.session_state.target}")
        st.markdown(f"**Divisibility:** {check_divisibility(st.session_state.target)}")
        st.markdown(f"**Range:** {check_range(st.session_state.target)}")
    else:
        st.markdown("*Hidden until game ends*")


if st.checkbox("🔧 Debug Mode (Cheat)"):
    st.markdown(f"**Secret Target:** {st.session_state.target}")
    st.markdown(f"**All Guesses:** {st.session_state.guesses}")