import streamlit as st
import random
import string
import re

# Page config
st.set_page_config(page_title="Password Generator", layout="centered")

# Title
st.title("🔐 Random Password Generator")
st.write("Generate strong and secure passwords easily!")

# ---------------- INPUT SECTION ----------------
length = st.slider("Select Password Length", 4, 32, 12)

col1, col2, col3 = st.columns(3)

with col1:
    use_letters = st.checkbox("Letters", value=True)
with col2:
    use_numbers = st.checkbox("Numbers", value=True)
with col3:
    use_symbols = st.checkbox("Symbols", value=True)

exclude_chars = st.text_input("Exclude Characters (optional)", "")

# ---------------- PASSWORD FUNCTION ----------------
def generate_password(length, use_letters, use_numbers, use_symbols, exclude_chars):
    characters = ""

    if use_letters:
        characters += string.ascii_letters
    if use_numbers:
        characters += string.digits
    if use_symbols:
        characters += string.punctuation

    # Remove excluded characters
    characters = ''.join(c for c in characters if c not in exclude_chars)

    if not characters:
        return None

    password = ''.join(random.choice(characters) for _ in range(length))
    return password

# ---------------- STRENGTH CHECK ----------------
def check_strength(password):
    score = 0

    if len(password) >= 8:
        score += 1
    if re.search("[A-Z]", password):
        score += 1
    if re.search("[0-9]", password):
        score += 1
    if re.search("[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1

    return score

# ---------------- SESSION STATE ----------------
if "password" not in st.session_state:
    st.session_state.password = ""

# ---------------- GENERATE BUTTON ----------------
if st.button("Generate Password"):
    pwd = generate_password(length, use_letters, use_numbers, use_symbols, exclude_chars)

    if pwd:
        st.session_state.password = pwd
    else:
        st.error("⚠️ Select at least one character type!")

# ---------------- DISPLAY RESULT ----------------
if st.session_state.password:
    st.success("✅ Password Generated")
    st.code(st.session_state.password, language="text")

    # Strength Meter
    strength = check_strength(st.session_state.password)

    st.subheader("🔒 Password Strength")
    st.progress(strength / 4)

    if strength == 1:
        st.error("Weak Password")
    elif strength == 2:
        st.warning("Medium Password")
    elif strength == 3:
        st.info("Good Password")
    elif strength == 4:
        st.success("Strong Password")

# ---------------- COPY BUTTON ----------------
if st.session_state.password:
    if st.button("📋 Copy to Clipboard"):
        st.write("Copy this password manually 👇")
        st.code(st.session_state.password, language="text")