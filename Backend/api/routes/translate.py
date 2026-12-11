
from fastapi import APIRouter, HTTPException

from Backend.schemas.translation import (
    TranslationRequest,
    TranslationResponse
)
from Backend.services.translator import translate_text
from Backend.database.operations import save_translation


router = APIRouter(
    prefix="/api/v1/translate",
    tags=["Translation"]
)


@router.post("/", response_model=TranslationResponse)
async def translate(request: TranslationRequest):
    try:
        result = await translate_text(
            text=request.text,
            source_language=request.source_language,
            target_language=request.target_language
        )

        save_translation(
            original_text=result["original_text"],
            translated_text=result["translated_text"],
            source_language=result["source_language"],
            target_language=result["target_language"]
        )

        return TranslationResponse(**result)

    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))

    except Exception as error:
        print(f"Translation API error: {error}")
        raise HTTPException(
            status_code=500,
            detail="Internal server error"
        )
