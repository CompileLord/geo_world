"""
Gemini 2.5 Flash AI service for country recognition from images.
"""

import base64
import io
import json
import logging

from django.conf import settings
from PIL import Image

logger = logging.getLogger(__name__)


def get_client_ip(request):
    """Extract client IP from request."""
    x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded_for:
        return x_forwarded_for.split(',')[0].strip()
    return request.META.get('REMOTE_ADDR')


def recognize_country_from_image(image_file) -> dict:
    """
    Accept an image file, send to Gemini 2.5 Flash,
    return dict: {country, confidence, explanation}
    """
    import google.generativeai as genai

    api_key = settings.GOOGLE_AI_KEY
    if not api_key or api_key == 'your_google_ai_studio_api_key':
        raise ValueError('GOOGLE_AI_KEY is not configured. Set it in your .env file.')

    genai.configure(api_key=api_key)
    model = genai.GenerativeModel("gemini-2.5-flash")

    # Convert image to base64
    img = Image.open(image_file)

    # Resize if too large (max 1024px on longest side)
    max_size = 1024
    if max(img.size) > max_size:
        ratio = max_size / max(img.size)
        new_size = (int(img.size[0] * ratio), int(img.size[1] * ratio))
        img = img.resize(new_size, Image.Resampling.LANCZOS)

    # Convert to JPEG
    buffer = io.BytesIO()
    if img.mode in ('RGBA', 'P'):
        img = img.convert('RGB')
    img.save(buffer, format="JPEG", quality=85)
    image_data = base64.b64encode(buffer.getvalue()).decode()

    prompt = """
    Look at this image carefully. Identify which country it represents.
    Consider: flags, landmarks, cultural symbols, landscapes, or any country-specific elements.

    Respond ONLY with valid JSON (no markdown, no code fences):
    {
      "country": "Country Name in English",
      "confidence": 0.0 to 1.0,
      "explanation": "Brief explanation why"
    }
    """

    try:
        response = model.generate_content([
            {"mime_type": "image/jpeg", "data": image_data},
            prompt
        ])

        raw_text = response.text.strip()

        # Clean up response — remove markdown code fences if present
        if raw_text.startswith('```'):
            raw_text = raw_text.split('\n', 1)[1]  # Remove first line
            if raw_text.endswith('```'):
                raw_text = raw_text[:-3].strip()

        result = json.loads(raw_text)
        result['raw_response'] = response.text
        return result

    except json.JSONDecodeError as e:
        logger.error(f"Failed to parse Gemini response: {e}")
        return {
            'country': 'Unknown',
            'confidence': 0.0,
            'explanation': 'Could not parse AI response.',
            'raw_response': getattr(response, 'text', str(e)),
        }
    except Exception as e:
        logger.error(f"Gemini API error: {e}")
        raise


def translate_text(text: str, target_language: str) -> str:
    """
    Translate text to target language (en, ru, tg) using Gemini 2.0 Flash.
    """
    import google.generativeai as genai

    if not text:
        return ""

    api_key = settings.GOOGLE_AI_KEY
    if not api_key or api_key == 'your_google_ai_studio_api_key':
        raise ValueError('GOOGLE_AI_KEY is not configured. Set it in your .env file.')

    genai.configure(api_key=api_key)
    model = genai.GenerativeModel("gemini-2.0-flash")

    language_map = {
        'en': 'English',
        'ru': 'Russian',
        'tg': 'Tajik'
    }
    lang_name = language_map.get(target_language, 'English')

    prompt = f"""
    Translate the following text to {lang_name}. 
    Provide ONLY the translated text without any explanations or quotes.
    Keep the meaning and style intact.

    Text: {text}
    """

    try:
        response = model.generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        logger.error(f"Translation failed: {e}")
        return text  # Fallback to original text

