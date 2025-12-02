import streamlit as st
import random

st.title("🎯 Simple Number Guessing Game")

# Initialize the random number in session state
if "number" not in st.session_state:
    st.session_state.number = random.randint(1, 100)

st.write("I'm thinking of a number between **1 and 100**. Can you guess it?")

# User input
guess = st.number_input("Enter your guess:", min_value=1, max_value=100, step=1)

if st.button("Submit Guess"):
    if guess < st.session_state.number:
        st.warning("Too low! Try again.")
    elif guess > st.session_state.number:
        st.warning("Too high! Try again.")
    else:
        st.success("🎉 Correct! You guessed the number!")
        st.balloons()
        # Reset the game
        st.session_state.number = random.randint(1, 100)

if st.button("Restart Game"):
    st.session_state.number = random.randint(1, 100)
    st.info("Game restarted! Try guessing again.")
