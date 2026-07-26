"""
Uses Claude's vision capability to identify food in an uploaded photo and
estimate nutrition. Requires ANTHROPIC_API_KEY to be set in the environment
(see .env.example).
"""

import os
import json
import base64
import re

from anthropic import Anthropic

MODEL = os.getenv("ANTHROPIC_MODEL", "claude-sonnet-4-6")

_client = None


def get_client() -> Anthropic:
    global _client
    if _client is None:
        api_key = os.getenv("ANTHROPIC_API_KEY")
        if not api_key or api_key == "your-api-key-here":
            raise RuntimeError(
                "ANTHROPIC_API_KEY is not set. Add it to backend/.env (see .env.example)."
            )
        _client = Anthropic(api_key=api_key)
    return _client


ANALYSIS_PROMPT = """You are a nutrition estimation assistant. Look at this photo of food and:

1. Identify each distinct food item visible.
2. Estimate a realistic portion size in grams for each item, based on typical serving sizes and what's visible in the image.
3. Estimate calories, protein (g), fat (g), and carbohydrates (g) for each item's portion.
4. Provide a total for the whole plate/meal.

Respond with ONLY a raw JSON object (no markdown fences, no commentary) in exactly this shape:

{
  "items": [
    {"name": "string", "estimated_grams": number, "calories": number, "protein": number, "fat": number, "carbs": number}
  ],
  "total": {"calories": number, "protein": number, "fat": number, "carbs": number},
  "confidence_note": "one short sentence about estimation uncertainty"
}

If you cannot identify any food in the image, return items as an empty list and explain why in confidence_note."""


def _extract_json(text: str) -> dict:
    # Strip markdown code fences if the model adds them despite instructions.
    cleaned = re.sub(r"^```(?:json)?|```$", "", text.strip(), flags=re.MULTILINE).strip()
    return json.loads(cleaned)


def analyze_food_image(image_bytes: bytes, media_type: str = "image/jpeg") -> dict:
    """
    Sends an image to Claude and returns a structured nutrition estimate.
    Raises ValueError if the model's response isn't parseable JSON.
    """
    client = get_client()
    b64_image = base64.b64encode(image_bytes).decode("utf-8")

    response = client.messages.create(
        model=MODEL,
        max_tokens=1024,
        messages=[
            {
                "role": "user",
                "content": [
                    {
                        "type": "image",
                        "source": {
                            "type": "base64",
                            "media_type": media_type,
                            "data": b64_image,
                        },
                    },
                    {"type": "text", "text": ANALYSIS_PROMPT},
                ],
            }
        ],
    )

    text_blocks = [block.text for block in response.content if block.type == "text"]
    raw_text = "\n".join(text_blocks)

    try:
        return _extract_json(raw_text)
    except (json.JSONDecodeError, ValueError) as e:
        raise ValueError(f"Could not parse model response as JSON: {e}\nRaw response: {raw_text}")
