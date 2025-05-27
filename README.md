# ConstructCopilot AI 🤖

An intelligent document assistant that helps you analyze construction documents using AI.

## Features

- 📄 Upload and process various document types (PDF, DOCX, TXT, CSV)
- 🔍 Advanced document search using semantic similarity
- 💬 Natural language Q&A powered by Google's Gemini AI
- 🔒 Secure authentication with Firebase
- 📊 Vector-based document storage with ChromaDB

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Configure credentials:
   - Create `.streamlit/secrets.toml` with:
     ```toml
     GEMINI_API_KEY = "your-gemini-api-key"
     FIREBASE_CREDENTIALS = {
       # Your Firebase service account key JSON
     }
     FIREBASE_STORAGE_BUCKET = "your-storage-bucket"
     ```

3. Run the application:
   ```bash
   streamlit run app/main.py
   ```

## Project Structure

```
constructcopilot/
├── app/                    # Streamlit application
├── backend/               # Core processing logic
├── firebase/             # Firebase integration
├── .streamlit/           # Streamlit configuration
└── requirements.txt      # Python dependencies
```

## Security

- All documents are stored securely in Firebase Storage
- User authentication required for access
- Document access restricted to document owners
- Secure credential management with Streamlit secrets

## License

MIT License