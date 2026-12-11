# 🌐 Language Translator Chatbot

A multilingual language translation application built using **Python, FastAPI, Streamlit, and MongoDB Atlas**. The application allows users to translate text between 100+ languages with automatic source-language detection.

## 🚀 Project Overview

The Language Translator Chatbot provides a simple and user-friendly interface for translating text into different languages.

It uses Streamlit for the frontend, FastAPI for backend API development, Google Translate through the `googletrans` library for translation, and MongoDB Atlas for storing translation history.

## ✨ Features

- 🌍 Supports 100+ languages.
- 🔍 Automatic source-language detection.
- 🔄 Swap source and target languages.
- ⚡ Fast translation through REST APIs.
- 💾 Save translation records in MongoDB Atlas.
- 🧩 Separate frontend and backend architecture.
- 📄 Pydantic-based request and response validation.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Frontend development |
| FastAPI | Backend API development |
| MongoDB Atlas | Cloud database |
| PyMongo | MongoDB integration |
| Googletrans | Language translation |
| Pydantic | Data validation |
| Git & GitHub | Version control |

## 📁 Project Structure

```text
CHATBOT/
│
├── Frontend/
│   ├── app.py
│   ├── components/
│   └── services/
│       ├── api_client.py
│       └── languages.py
│
├── Backend/
│   ├── main.py
│   ├── api/
│   │   └── routes/
│   │       └── translate.py
│   ├── database/
│   │   ├── connection.py
│   │   └── operations.py
│   ├── schemas/
│   │   └── translation.py
│   └── services/
│       └── translator.py
│
├── tests/
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/rohan-04-dev/Translator_Chatbot.git
```

### 2. Navigate to the Project

```bash
cd Translator_Chatbot
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file in the project root using `.env.example` as a template.

Configure your MongoDB Atlas credentials:

```env
MONGODB_USERNAME=your_database_username
MONGODB_PASSWORD=your_database_password
MONGODB_CLUSTER=your_cluster.mongodb.net
DATABASE_NAME=translator_chatbot
```

Never upload your actual `.env` file or database credentials to GitHub.

### 6. Start the Backend

From the project root:

```bash
uvicorn Backend.main:app --reload
```

Backend URL:

http://127.0.0.1:8000

API documentation:

http://127.0.0.1:8000/docs

### 7. Start the Frontend

Open another terminal and execute:

```bash
streamlit run Frontend/app.py
```

Frontend URL:

http://localhost:8501

## 🔌 API Endpoint

### Translate Text

**Endpoint:**

```http
POST /api/v1/translate/
```

**Request Body:**

```json
{
    "text": "Hello, how are you?",
    "source_language": "en",
    "target_language": "hi"
}
```

**Example Response:**

```json
{
    "original_text": "Hello, how are you?",
    "translated_text": "आप कैसे हैं?",
    "source_language": "en",
    "target_language": "hi"
}
```

## 🗄️ Database

MongoDB Atlas is used to store translation records.

**Database:** `translator_chatbot`

**Collection:** `translations`

Each translation record stores:

- Original text
- Translated text
- Source language
- Target language

## 🔮 Future Enhancements

- Translation history interface.
- Delete translation history.
- User registration and authentication.
- Improved translation accuracy.
- AI-powered translation features.
- Automated testing with PyTest.
- Cloud deployment.

## 👨‍💻 Developer

**Rohan Taiwade**

GitHub: [rohan-04-dev](https://github.com/rohan-04-dev)

## 📄 License

This project is currently developed for learning and educational purposes.