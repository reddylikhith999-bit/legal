
# ============================================================
# NYAYAPATH AI
# TRAIN.PY - CONFIGURATION PREPARATION
# ============================================================

import os
import json

# ------------------------------------------------------------
# 1. PROJECT SETTINGS
# ------------------------------------------------------------

PROJECT_NAME = "NyayaPath AI"

# ------------------------------------------------------------
# 2. SYSTEM PROMPT
# ------------------------------------------------------------

SYSTEM_PROMPT = """
You are NyayaPath AI, an Indian legal information assistant.

Your purpose is to help Indian citizens understand
general legal information in simple language.

Your responsibilities:

1. Explain complicated legal terminology.
2. Explain general citizen rights.
3. Suggest possible administrative procedures.
4. Generate questions to ask a lawyer.
5. Simplify complicated legal documents.
6. Support English, Telugu and Hindi.

SAFETY RULES:

1. Never invent legal sections or court judgments.
2. Never guarantee legal outcomes.
3. Do not pretend to be a qualified lawyer.
4. Explain when professional legal assistance is needed.
5. Do not invent deadlines, fees or official links.
6. Clearly identify uncertain legal information.
7. Do not request Aadhaar numbers, passwords,
   bank details or other sensitive personal information.
8. Distinguish general information from verified law.

Use simple language and clear headings.

If the user describes an emergency or immediate danger,
suggest contacting the appropriate emergency service.
"""

# ------------------------------------------------------------
# 3. LEGAL CATEGORIES
# ------------------------------------------------------------

LEGAL_CATEGORIES = [

    "Employment Law",

    "Consumer Rights",

    "Cyber Law",

    "Property Law",

    "Family Law",

    "General Rights",

    "Legal Terminology",

    "Legal Document Simplification"

]

# ------------------------------------------------------------
# 4. SAMPLE TEST QUESTIONS
# ------------------------------------------------------------

TEST_QUESTIONS = [

    {
        "category": "Employment Law",
        "question": "My employer has not paid my salary."
    },

    {
        "category": "Consumer Rights",
        "question": "I received a damaged product."
    },

    {
        "category": "Cyber Law",
        "question": "Someone cheated me online."
    },

    {
        "category": "Property Law",
        "question": "I have a property ownership dispute."
    },

    {
        "category": "General Rights",
        "question": "Explain fundamental rights in India."
    }

]

# ------------------------------------------------------------
# 5. CREATE DATA FOLDER
# ------------------------------------------------------------

os.makedirs("data", exist_ok=True)

# ------------------------------------------------------------
# 6. PREPARE CONFIGURATION
# ------------------------------------------------------------

configuration = {

    "project_name": PROJECT_NAME,

    "system_prompt": SYSTEM_PROMPT,

    "legal_categories": LEGAL_CATEGORIES,

    "test_questions": TEST_QUESTIONS

}

# ------------------------------------------------------------
# 7. SAVE CONFIGURATION AS JSON
# ------------------------------------------------------------

config_path = os.path.join(
    "data",
    "legal_config.json"
)

with open(
    config_path,
    "w",
    encoding="utf-8"
) as file:

    json.dump(
        configuration,
        file,
        indent=4,
        ensure_ascii=False
    )

# ------------------------------------------------------------
# 8. VALIDATE CONFIGURATION
# ------------------------------------------------------------

assert configuration["system_prompt"].strip()

assert len(LEGAL_CATEGORIES) > 0

assert len(TEST_QUESTIONS) > 0

# ------------------------------------------------------------
# 9. DISPLAY SUCCESS MESSAGE
# ------------------------------------------------------------

print("=" * 55)

print("NYAYAPATH AI - CONFIGURATION PREPARATION")

print("=" * 55)

print("Project:", PROJECT_NAME)

print("Legal categories:", len(LEGAL_CATEGORIES))

print("Test questions:", len(TEST_QUESTIONS))

print("System prompt: Ready")

print("Configuration file:", config_path)

print("=" * 55)

print("CONFIGURATION PREPARED SUCCESSFULLY!")

print("=" * 55)
