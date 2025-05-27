import streamlit as st
from firebase_admin import auth
import google.generativeai as genai
from pathlib import Path
import sys

# Add project root to Python path
sys.path.append(str(Path(__file__).parent.parent))

from backend.file_parser import parse_file
from backend.vectorstore import VectorStore
from backend.gemini_rag import GeminiRAG
from firebase.firebase_utils import initialize_firebase, get_user_files
from app.chat import ChatInterface
from app.upload import FileUploader

# Page config
st.set_page_config(
    page_title="ConstructCopilot AI",
    page_icon="🤖",
    layout="wide"
)

def initialize_session_state():
    if "user" not in st.session_state:
        st.session_state.user = None
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []
    if "vector_store" not in st.session_state:
        st.session_state.vector_store = VectorStore()
    if "rag" not in st.session_state:
        st.session_state.rag = GeminiRAG()

def main():
    initialize_session_state()
    initialize_firebase()
    
    # Authentication
    if not st.session_state.user:
        st.title("Welcome to ConstructCopilot AI 🤖")
        st.write("Please sign in to continue")
        
        if st.button("Sign in with Google"):
            try:
                # Firebase authentication flow would go here
                # For now, we'll use a mock user
                st.session_state.user = {"email": "demo@example.com", "uid": "demo123"}
                st.rerun()
            except Exception as e:
                st.error(f"Authentication failed: {str(e)}")
        return

    # Main interface
    st.title(f"ConstructCopilot AI 🤖")
    
    # Sidebar with user files
    with st.sidebar:
        st.subheader("Your Documents")
        user_files = get_user_files(st.session_state.user["uid"])
        for file in user_files:
            st.write(f"📄 {file['name']}")
        
        if st.button("Sign Out"):
            st.session_state.clear()
            st.rerun()

    # Main content area
    col1, col2 = st.columns([1, 2])
    
    with col1:
        FileUploader().render()
    
    with col2:
        ChatInterface().render()

if __name__ == "__main__":
    main()