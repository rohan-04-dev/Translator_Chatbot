
import requests

BASE_URL = "http://127.0.0.1:8000"


def translate_text(text, source_language, target_language):

    url = f"{BASE_URL}/api/v1/translate/"

    payload = {
        "text": text,
        "source_language": source_language,
        "target_language": target_language
    }

    try:
        response = requests.post(
            url,
            json=payload,
            timeout=30
        )

        response.raise_for_status()

        return response.json()

    except requests.exceptions.RequestException as error:
        raise Exception(f"Translation API error: {error}")
