
from fastapi import FastAPI
from Backend.database.connection import check_connection
from Backend.api.routes.translate import router as translate_router



app = FastAPI(
    title="Language Translator Chatbot API",
    description="Backend API for translating text into 100+ languages.",
    version="1.0.0"
)

app.include_router(translate_router)

@app.on_event("startup")
async def startup_event():
    if check_connection():
        print("MongoDB connected successfully!")
    else:
        print("MongoDB connection failed!")
        
@app.get("/")
async def root():
    return {
        "message": "Welcome to Language Translator Chatbot API",
        "status": "Backend is running successfully"
    }


@app.get("/health")
async def health_check():
    return {
        "status": "healthy"
    }



