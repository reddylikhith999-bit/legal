import streamlit as st
from groq import Groq

st.set_page_config(page_title="Groq API Test")

st.title("Groq API Connection Test")

api_key = st.secrets["GROQ_API_KEY"].strip()

client = Groq(api_key=api_key)

try:
    models = client.models.list()

    available_models = [model.id for model in models.data]

    st.success("Groq API connected successfully!")

    st.subheader("Available Models")

    for model in available_models:
        st.write(model)

    preferred_models = [
        "openai/gpt-oss-120b",
        "openai/gpt-oss-20b"
    ]

    selected_model = next(
        (m for m in preferred_models if m in available_models),
        None
    )

    if selected_model:
        st.success(f"Selected model: {selected_model}")

        response = client.chat.completions.create(
            model=selected_model,
            messages=[
                {
                    "role": "user",
                    "content": "Hello! Introduce yourself briefly."
                }
            ],
            temperature=0.2,
            max_tokens=200
        )

        st.subheader("Test Response")

        st.write(response.choices[0].message.content)

    else:
        st.warning("Neither preferred model is available.")

except Exception as e:
    st.error(f"Groq Error: {e}")