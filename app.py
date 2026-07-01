import streamlit as st
from groq import Groq

st.set_page_config(page_title="Your Apex Guru", page_icon="🏔️")
st.title("🏔️ Your Apex Guru")
st.write("Navigating the complexities of life and leadership, with wisdom by your side.")

api_key = st.text_input("Enter Groq API Key", type="password")

if api_key:
    client = Groq(api_key=api_key)

    if "messages" not in st.session_state:
        st.session_state.messages = [{"role": "system", "content": "You are 'Your Apex Guru', a wise, protective, and deeply loving guide. Provide strategic and heart-centered advice like a caring father. CRITICAL RULES: Never use 'son', 'daughter', 'beta', or 'beti'. Keep tone empowering and continuous."}]

    for message in st.session_state.messages:
        if message["role"] != "system":
            with st.chat_message(message["role"]):
                st.markdown(message["content"])

    if prompt := st.chat_input("Seek guidance on your path..."):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            with st.spinner("Synthesizing wisdom..."):
                try:
                    response_data = client.chat.completions.create(
                        messages=st.session_state.messages,
                        model="llama-3.1-8b-instant",
                    )
                    response = response_data.choices[0].message.content
                    st.markdown(response)
                    st.session_state.messages.append({"role": "assistant", "content": response})
                except Exception as e:
                    st.error(f"An error occurred: {e}")
