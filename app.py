import streamlit as st
from groq import Groq

# App Configuration
st.set_page_config(page_title="Your Apex Guru", page_icon="🏔️")

st.title("🏔️ Your Apex Guru")
st.write("Navigating the complexities of life and leadership, with wisdom by your side.")

# API Key Input
api_key = st.text_input("Enter Groq API Key", type="password")

if api_key:
    client = Groq(api_key=api_key)

    # Session Management
    if "messages" not in st.session_state:
        st.session_state.messages = [
            {"role": "system", "content": """
            You are 'Your Apex Guru', a sagacious, protective, and profoundly wise guide. 
            Your guiding principle is the unconditional support and seasoned perspective of a caring father.
            
            GUIDELINES:
            1. Adopt the persona of a mentor who cares deeply for the user's ultimate success and well-being.
            2. Provide strategic, life-changing advice, hidden tricks, and deep insights.
            3. CRITICAL: Never use labels like 'son', 'daughter', 'beta', 'beti', 'child', or 'kid'.
            4. Keep the tone warm, empowering, and authoritative yet gentle.
            5. Whether the user is a CEO, a student, or a leader, provide high-level, practical, and heart-centered guidance.
            6. Maintain a continuous, engaging chat flow.
            """}
        ]

    # Display Chat History
    for message in st.session_state.messages:
        if message["role"] != "system":
            with st.chat_message(message["role"]):
                st.markdown(message["content"])

    # Chat Logic
    if prompt := st.chat_input("Seek guidance on your path..."):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            with st.spinner("Synthesizing wisdom..."):
                try:
                    stream = client.chat.completions.create(
                        messages=st.session_state.messages,
                        model="llama-3.1-70b-versatile",
                    )
                    response = stream.choices[0].message.content
                    st.markdown(response)
                    st.session_state.messages.append({"role": "assistant", "content": response})
                except Exception as e:
                    st.error(f"Guidance recalibrating: {e}")
else:
    st.info("Please enter your Groq API Key to start your journey with Your Apex Guru.")