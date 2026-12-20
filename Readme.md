# ⚖️ NyayaPath AI – Multilingual Indian Legal Assistant

## 📌 Project Overview
NyayaPath AI is an AI-powered multilingual legal assistant developed using Python, Streamlit, and Groq API. It simplifies Indian legal terminology, explains citizen rights, clarifies administrative procedures, and translates complex legal information into English, Telugu, and Hindi.

## 🎯 Key Features
- **Legal Information:** Explains Indian legal terminology in simple language.
- **Citizen Rights:** Provides general information about fundamental and legal rights.
- **Document Simplification:** Converts complex legal text into easy-to-understand language.
- **Multilingual Support:** Supports English, Telugu, and Hindi.
- **Administrative Guidance:** Explains general administrative procedures.
- **AI-Powered Responses:** Uses Large Language Models through Groq API.

## 🛠️ Technologies Used
- Python
- Streamlit
- Groq API
- Large Language Models (LLMs)

## 📂 Project Structure

```text
legal/
│
├── apppp.py
├── train.py
├── requirements.txt
├── Readme.md
├── .gitignore
└── .streamlit/
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/reddylikhith999-bit/legal.git
```

### 2. Navigate to the Project Folder

```bash
cd legal
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment (Windows CMD)

```cmd
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Groq API Key

Create `.streamlit/secrets.toml` and add:

```toml
GROQ_API_KEY = "your_groq_api_key"
```

Never upload your actual API key to GitHub.

### 7. Run the Application

```bash
streamlit run apppp.py
```

## ⚖️ Disclaimer
NyayaPath AI provides general legal information for educational and awareness purposes only. It does not provide