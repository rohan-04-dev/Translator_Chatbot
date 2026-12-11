
from Backend.database.connection import get_database

database = get_database()

translations_collection = database["translations"]


def save_translation(
    original_text,
    translated_text,
    source_language,
    target_language
):
    translation = {
        "original_text": original_text,
        "translated_text": translated_text,
        "source_language": source_language,
        "target_language": target_language
    }

    result = translations_collection.insert_one(translation)

    return str(result.inserted_id)


def get_translation_history(limit=50):
    records = translations_collection.find().sort(
        "_id", -1
    ).limit(limit)

    return [
        {
            "id": str(record["_id"]),
            "original_text": record["original_text"],
            "translated_text": record["translated_text"],
            "source_language": record["source_language"],
            "target_language": record["target_language"]
        }
        for record in records
    ]


def delete_translation(translation_id):
    from bson import ObjectId

    result = translations_collection.delete_one(
        {"_id": ObjectId(translation_id)}
    )

    return result.deleted_count > 0
