import os
import streamlit as st
from groq import Groq

# ==================================================
# NYAYAPATH AI - MULTILINGUAL INDIAN LEGAL ASSISTANT
# Languages: English, Telugu and Hindi
# ==================================================

st.set_page_config(
    page_title="NyayaPath AI",
    page_icon="⚖️",
    layout="centered"
)

# -------------------- CUSTOM CSS --------------------

st.markdown("""
<style>
.stApp {
    background-color: #f8fafc;
}
.main-title {
    color: #1e3a5f;
    text-align: center;
    font-size: 38px;
    font-weight: bold;
}
.subtitle {
    color: #64748b;
    text-align: center;
    font-size: 17px;
}
.stButton > button {
    background-color: #1e3a5f;
    color: white;
    border-radius: 8px;
    border: none;
    width: 100%;
}
.stButton > button:hover {
    background-color: #d97706;
    color: white;
}
</style>
""", unsafe_allow_html=True)

# -------------------- HEADER --------------------

st.markdown(
    '<h1 class="main-title">⚖️ NyayaPath AI</h1>',
    unsafe_allow_html=True
)
st.markdown(
    '<p class="subtitle">Making Indian Legal Information Accessible to Every Citizen.</p>',
    unsafe_allow_html=True
)
st.divider()

# -------------------- API KEY --------------------

api_key = os.getenv("GROQ_API_KEY", "").strip()

if not api_key:
    try:
        api_key = st.secrets["GROQ_API_KEY"].strip()
    except Exception:
        api_key = ""

if not api_key:
    st.error("Groq API key not found.")
    st.info(
        'Create a file named .streamlit/secrets.toml inside your project folder '
        'and add this line:\n\nGROQ_API_KEY = "YOUR_NEW_GROQ_API_KEY"'
    )
    st.stop()

try:
    client = Groq(api_key=api_key)
except Exception as error:
    st.error(f"Could not initialize Groq: {error}")
    st.stop()

# -------------------- MODEL DISCOVERY --------------------

@st.cache_data(ttl=300, show_spinner=False)
def get_available_model_ids():
    """Return model IDs visible to this Groq API account."""
    model_response = client.models.list()
    return [item.id for item in model_response.data]

try:
    available_models = get_available_model_ids()
except Exception as error:
    st.error(f"Could not retrieve Groq models: {error}")
    st.info("Check your internet connection and Groq API key.")
    st.stop()

# Prefer these models only if the API lists them.
preferred_models = [
    "openai/gpt-oss-120b",
    "openai/gpt-oss-20b"
]

selected_model = next(
    (model for model in preferred_models if model in available_models),
    None
)

# If neither preferred model is listed, use a listed model with a likely
# chat-capable family name. The chat request below is the final compatibility test.
if selected_model is None:
    fallback_models = [
        model for model in available_models
        if any(term in model.lower() for term in ("llama", "qwen", "gpt-oss"))
    ]
    if fallback_models:
        selected_model = fallback_models[0]

if selected_model is None:
    st.error("No suitable chat model was found in the models returned by Groq.")
    st.write("Models returned by your Groq account:")
    st.code("\n".join(available_models) if available_models else "No models returned.")
    st.stop()

# -------------------- SESSION STATE --------------------

if "history" not in st.session_state:
    st.session_state.history = []

# -------------------- SIDEBAR SETTINGS --------------------

st.sidebar.title("⚙️ Settings")

target_language = st.sidebar.selectbox(
    "Choose output / translation language",
    ["English", "Telugu", "Hindi"]
)

feature = st.sidebar.selectbox(
    "Select a feature",
    [
        "Translate Legal Text",
        "Explain Legal Terminology",
        "Understand Citizen Rights",
        "Administrative Procedures",
        "Generate Questions for a Lawyer",
        "Simplify Legal Documents"
    ]
)

answer_style = st.sidebar.selectbox(
    "Answer style",
    ["Simple Explanation", "Step-by-Step Explanation", "Short Answer"]
)

st.sidebar.caption(f"AI model: {selected_model}")

if st.sidebar.button("🗑️ Clear Chat"):
    st.session_state.history = []
    st.rerun()

# -------------------- PROMPT CONFIGURATION --------------------

language_rules = {
    "English": (
        "Write entirely in clear, natural English. Use English script."
    ),
    "Telugu": (
        "Write entirely in natural Telugu using Telugu script (తెలుగు లిపి). "
        "Do not write Telugu using English letters. Keep unavoidable legal "
        "terms or official names in brackets when useful."
    ),
    "Hindi": (
        "Write entirely in natural Hindi using Devanagari script (हिन्दी). "
        "Do not write Hindi using English letters. Keep unavoidable legal "
        "terms or official names in brackets when useful."
    )
}

feature_instructions = {
    "Translate Legal Text": (
        "TRANSLATION TASK: Translate the complete user-provided text into the "
        "selected output language. This is translation, not summarization or "
        "legal explanation. Preserve the meaning, tone, paragraph breaks, "
        "bullet points, names, dates, amounts, legal section numbers, case "
        "references and formatting. Do not omit or add information. If a legal "
        "term has no exact equivalent, translate it as accurately as possible "
        "and retain the original term in brackets. Return the translated text "
        "directly without an introduction."
    ),
    "Explain Legal Terminology": (
        "Explain the legal term in simple words. Give its meaning and a simple "
        "example. Do not invent a legal definition."
    ),
    "Understand Citizen Rights": (
        "Explain the relevant general citizen rights in India in simple words. "
        "Do not invent constitutional articles or legal provisions. If unsure, "
        "say that the user should verify the current law."
    ),
    "Administrative Procedures": (
        "Explain the general administrative process in clear steps. Mention "
        "that procedures and required documents can vary by state and authority."
    ),
    "Generate Questions for a Lawyer": (
        "Generate practical, clear questions the user can ask a qualified "
        "lawyer about this situation. Do not decide the user's case."
    ),
    "Simplify Legal Documents": (
        "Explain the supplied legal text in simple language. Identify important "
        "terms, duties, dates and possible implications. Do not change its "
        "meaning or claim to provide a binding legal interpretation."
    )
}

style_instructions = {
    "Simple Explanation": "Use simple language suitable for an ordinary citizen.",
    "Step-by-Step Explanation": "Organize the answer into clear numbered steps.",
    "Short Answer": "Keep the answer concise and include only essential points."
}

# -------------------- MAIN INPUT --------------------

st.subheader("🌐 Multilingual Legal Assistant")

if feature == "Translate Legal Text":
    st.write(
        "Paste legal text in English, Telugu or Hindi. NyayaPath AI will "
        f"translate it into **{target_language}**."
    )
    input_label = "Enter the text you want to translate"
    placeholder = "Paste your legal text here..."
else:
    st.write(
        "Ask a legal-information question or paste legal text. "
        f"The response will be in **{target_language}**."
    )
    input_label = "Enter your legal question or text"
    placeholder = "Example: What does equality before the law mean?"

user_input = st.text_area(
    input_label,
    height=180,
    placeholder=placeholder
)

generate_button = st.button(
    "🌐 Translate Text" if feature == "Translate Legal Text"
    else "⚖️ Generate Answer"
)

# -------------------- GENERATE RESPONSE --------------------

if generate_button:
    if not user_input.strip():
        st.warning("Please enter some text or a question first.")
    else:
        if feature == "Translate Legal Text":
            system_prompt = f"""
You are NyayaPath AI, a careful multilingual legal-text translator.

Your target language is {target_language}.
{language_rules[target_language]}

{feature_instructions[feature]}

Important:
- Detect the source language automatically; it may be English, Telugu or Hindi.
- Translate into {target_language}, even if the source text is in another language.
- If the source is already in {target_language}, state briefly that it is already
  in the selected language.
- Do not answer questions contained inside the text.
- Do not summarize, explain, interpret, or provide legal advice.
- Return only the translation (or the brief already-in-target-language notice).
"""
        else:
            system_prompt = f"""
You are NyayaPath AI, an Indian legal information assistant.

Your purpose is to make general Indian legal information easier to understand.

Selected output language: {target_language}
{language_rules[target_language]}

Task:
{feature_instructions[feature]}

Answer style:
{style_instructions[answer_style]}

Safety and accuracy:
1. Do not invent laws, sections, judgments, deadlines or legal provisions.
2. If you are unsure, clearly say so.
3. Do not pretend to be a lawyer.
4. Distinguish general legal information from case-specific legal advice.
5. Encourage the user to consult a qualified lawyer for advice about a
   specific legal dispute.
6. Use the selected output language consistently.
"""

        messages = [{"role": "system", "content": system_prompt}]

        # Keep recent conversation context for the legal assistant features.
        # Each translation is independent so old messages cannot affect it.
        if feature != "Translate Legal Text":
            for item in st.session_state.history[-4:]:
                messages.append({
                    "role": "user",
                    "content": item["question"]
                })
                messages.append({
                    "role": "assistant",
                    "content": item["answer"]
                })

        messages.append({
            "role": "user",
            "content": user_input.strip()
        })

        try:
            with st.spinner("NyayaPath AI is processing your request..."):
                response = client.chat.completions.create(
                    model=selected_model,
                    messages=messages,
                    temperature=0.1 if feature == "Translate Legal Text" else 0.2,
                    max_tokens=2500
                )

                answer = response.choices[0].message.content

            if not answer:
                st.error("The AI returned an empty response. Please try again.")
            else:
                st.subheader(
                    "🌐 Translation" if feature == "Translate Legal Text"
                    else "📖 NyayaPath AI Response"
                )
                st.markdown(answer)

                st.session_state.history.append({
                    "question": user_input.strip(),
                    "answer": answer,
                    "feature": feature,
                    "language": target_language
                })

        except Exception as error:
            st.error(f"Could not generate a response: {error}")
            st.info(
                "If the error mentions model_not_found or an unsupported model, "
                "check the model IDs listed by your Groq account and select a "
                "chat-completion model that your account can use."
            )

# -------------------- CHAT HISTORY --------------------

if st.session_state.history:
    st.divider()
    st.subheader("🕘 Recent Conversation")

    for item in reversed(st.session_state.history[-5:]):
        with st.expander(
            f'{item["feature"]} — {item["language"]}'
        ):
            st.markdown("**Your input:**")
            st.write(item["question"])
            st.markdown("**NyayaPath AI:**")
            st.markdown(item["answer"])

# -------------------- DISCLAIMER AND FOOTER --------------------

st.divider()

st.warning(
    "Disclaimer: NyayaPath AI provides general legal information and "
    "language assistance only. It is not a substitute for advice from a "
    "qualified lawyer. Verify current laws and procedures with official "
    "sources or a legal professional."
)

st.markdown(
    """
    <p style="text-align:center; color:#64748b; font-size:13px;">
        ⚖️ <b>NyayaPath AI</b><br>
        Justice • Awareness • Empowerment<br>
        © 2026 NyayaPath AI
    </p>
    """,
    unsafe_allow_html=True
)
