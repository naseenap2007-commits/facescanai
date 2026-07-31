import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def analyze_skin(image_bytes, mime_type):
    prompt = """
You are FaceScan AI, an AI skincare assistant.

Analyze ONLY the visible features in the uploaded face image.

Return your answer in JSON using exactly this format:

{
  "skinType": "",
  "skinScore": "",
  "severity": "",
  "concerns": [],
  "morningRoutine": [],
  "nightRoutine": [],
  "recommendedIngredients": [],
  "tips": [],
  "disclaimer": ""
}

Important:
- Only describe visible skin characteristics.
- Do NOT diagnose medical conditions.
- If uncertain, say so.
- Include a disclaimer that this is not medical advice.
"""

    image_part = types.Part.from_bytes(
        data=image_bytes,
        mime_type=mime_type
    )

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=[prompt, image_part],
        config=types.GenerateContentConfig(
            temperature=0.3
        )
    )

    return response.text