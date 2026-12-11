
from googletrans import Translator


translator = Translator()


async def translate_text(text, source_language, target_language):

    try:
        if source_language == "auto":
            result = await translator.translate(
                text,
                dest=target_language
            )
        else:
            result = await translator.translate(
                text,
                src=source_language,
                dest=target_language
            )

        return {
            "original_text": text,
            "translated_text": result.text,
            "source_language": result.src,
            "target_language": result.dest
        }

    except Exception as error:
        raise ValueError(f"Translation failed: {str(error)}")
