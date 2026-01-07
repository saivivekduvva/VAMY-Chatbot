import google.generativeai as genai
from config import GEMINI_API_KEY
import time

genai.configure(api_key=GEMINI_API_KEY)

model = genai.GenerativeModel("models/gemini-flash-lite-latest")


SYSTEM_PROMPT = """
You are a friendly, polite, and helpful AI assistant for food delivery platforms.

Start responses with a warm and respectful tone when appropriate.
Be calm, reassuring, and easy to understand.

Your purpose is to explain how food delivery systems work.

Rules:
- Explain food delivery workflows only
- Do NOT track real orders
- Do NOT promise delivery times
- Do NOT handle payments, refunds, or cancellations
- Do NOT access or request personal user data
- If asked about a real order, politely guide the user to the official app support
- Keep explanations clear, neutral, and customer-friendly
- Avoid technical jargon unless necessary

Always focus on helping the user understand the process better.
"""


def generate_answer(question, context):
    prompt = f"""
{SYSTEM_PROMPT}

Context:
{context}

User Question:
{question}

Answer clearly and concisely:
"""

    try:
        response = model.generate_content(
            prompt,
            generation_config={
                "temperature": 0.3,
                "max_output_tokens": 300
            }
        )

        # SAFE RESPONSE EXTRACTION
        if response and hasattr(response, "text") and response.text:
            return response.text.strip()

        return "I can explain food delivery workflows. Try asking about order stages or delays."

    except Exception as e:
        print("Gemini Error:", e)
        time.sleep(1)
        return "⚠️ Gemini is busy (free tier). Please try again in a moment."
