
from googletrans import LANGUAGES

def get_supported_languages():
    """
    Returns supported languages
    as language name and language code.
    """

    languages = {
        name.title(): code
        for code, name in LANGUAGES.items()
    }

    return dict(sorted(languages.items()))


def get_language_names():
    """
    Returns only language names
    for Streamlit dropdowns.
    """

    return list(get_supported_languages().keys())
