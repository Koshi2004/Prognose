import os
from functools import lru_cache
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from google.genai import types

# backend/.env  (this file is backend/app/services/llm_service.py)
load_dotenv(Path(__file__).resolve().parents[2] / ".env")

SYSTEM_INSTRUCTION = (
    "You are a supportive study mentor for school students. "
    "Give practical, specific and encouraging advice. "
    "Never be harsh and never claim certainty about the future. "
    "Reply in plain text only, with exactly 3 short bullet points, each starting with '- '. "
    "Keep the whole reply under 80 words."
)

STUDYTIME_LABELS = {
    1: "less than 2 hours per week",
    2: "2 to 5 hours per week",
    3: "5 to 10 hours per week",
    4: "more than 10 hours per week",
}


@lru_cache
def get_client() -> genai.Client:
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY is not set")
    return genai.Client(api_key=api_key)


def build_prompt(g1, g2, studytime, failures, absences, predicted_g3, risk_level) -> str:
    return f"""Student data (grades are out of 20, pass mark is 10):
- First period grade (G1): {g1}
- Second period grade (G2): {g2}
- Change from G1 to G2: {g2 - g1:+d}
- Weekly study time: {STUDYTIME_LABELS[studytime]}
- Past class failures: {failures}
- School absences: {absences}

A model estimates the final grade at {predicted_g3} out of 20, risk level: {risk_level}.

Give 3 practical tips that target this student's biggest weak points.
Do not repeat the numbers back and do not talk about the model or the estimate."""


def generate_advice(g1, g2, studytime, failures, absences, predicted_g3, risk_level) -> str:
    model = os.getenv("GEMINI_MODEL")
    if not model:
        raise RuntimeError("GEMINI_MODEL is not set")

    response = get_client().models.generate_content(
        model=model,
        contents=build_prompt(g1, g2, studytime, failures, absences, predicted_g3, risk_level),
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_INSTRUCTION,
            thinking_config=types.ThinkingConfig(thinking_level="MINIMAL"),
        ),
    )
    return (response.text or "").strip()