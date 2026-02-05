import streamlit as st

st.set_page_config(page_title="Birthday App", page_icon="🎂", layout="centered")

st.title("🎂 Birthday Celebration App")
st.subheader("Welcome to your special day!")

st.write("""
This is a Streamlit web application for your birthday celebration!
""")

col1, col2, col3 = st.columns(3)
with col1:
    st.metric("Happy", "Birthday", "🎉")
with col2:
    st.metric("Special", "Day", "✨")
with col3:
    st.metric("Love", "Always", "💖")

st.divider()

st.subheader("Your Birthday Message")
message = st.text_area("Add a birthday message:", placeholder="Type something special...")
if message:
    st.success(f"Message: {message}")

st.divider()

if st.button("🎈 Click for Birthday Surprise!"):
    st.balloons()
    st.success("Happy Birthday! 🎂💝")
