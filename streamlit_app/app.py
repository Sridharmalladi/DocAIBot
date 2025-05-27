import streamlit as st
import os
from dotenv import load_dotenv
import google.generativeai as genai
import firebase_admin
from firebase_admin import credentials, storage
import json
import tempfile
from pathlib import Path
import PyPDF2
import docx

# Load environment variables
load_dotenv()

# Page config
st.set_page_config(
    page_title="ConstructAI: Document Chatbot",
    page_icon="🏗️", # Construction icon
    layout="wide"
)

def extract_text_from_file(file_path, file_type):
    """Extract text from different file types."""
    try:
        if file_type == '.txt':
            with open(file_path, 'r', encoding='utf-8') as f:
                return f.read()
        elif file_type == '.pdf':
            with open(file_path, 'rb') as f:
                pdf_reader = PyPDF2.PdfReader(f)
                text = ""
                for page in pdf_reader.pages:
                    text += page.extract_text()
                return text
        elif file_type == '.docx':
            doc = docx.Document(file_path)
            return "\n".join([paragraph.text for paragraph in doc.paragraphs])
        else:
            st.warning(f"Unsupported file type: {file_type}") # Keep this warning emoji
            return None
    except Exception as e:
        st.error(f"Error reading file: {str(e)}") # Remove emoji
        return None

# Initialize Firebase
def initialize_firebase():
    try:
        # Check if Firebase is already initialized
        if not firebase_admin._apps:
            # Get Firebase credentials from secrets
            firebase_creds = dict(st.secrets["firebase"]["credentials"])
            storage_bucket = "constructai-461022.firebasestorage.app"
            
            # Initialize Firebase app
            cred = credentials.Certificate(firebase_creds)
            firebase_admin.initialize_app(cred, {
                'storageBucket': storage_bucket
            })
        return True
    except Exception as e:
        st.error(f"Firebase initialization error: {str(e)}") # Remove emoji
        return False

# Initialize Gemini
def initialize_gemini():
    try:
        # Configure Gemini API
        genai.configure(api_key=st.secrets["api_keys"]["gemini_api_key"])
        return True
    except Exception as e:
        st.error(f"Gemini initialization error: {str(e)}") # Remove emoji
        return False

def upload_to_firebase(file_path, file_name):
    try:
        bucket = storage.bucket()
        blob = bucket.blob(f"documents/{file_name}")
        blob.upload_from_filename(file_path)
        blob.upload_from_filename(file_path)
        return blob.public_url
    except Exception as e:
        st.error(f"Error uploading to Firebase: {str(e)}") # Remove emoji
        return None

def get_qa_response(question, document_content, chat_history):
    try:
        model = genai.GenerativeModel('gemini-1.5-flash')
        
        # Build the prompt with document content and chat history
        prompt_parts = [
            f"Based on the following document content, please answer the question. If the answer cannot be found in the document, say so.\n\nDocument Content:\n{document_content}\n\n"
        ]
        
        for message in chat_history:
            prompt_parts.append(f"{message['role']}: {message['content']}\n")
        
        prompt_parts.append(f"User: {question}\nAnswer:")

        # Initialize chat session if not already in session state
        if "chat" not in st.session_state:
             st.session_state.chat = model.start_chat(history=[])
        
        # Send the message to the model
        response = st.session_state.chat.send_message("\n".join(prompt_parts))
        
        # Append ONLY the model response to chat history in session state
        st.session_state.chat_history.append({"role": "Answer", "content": response.text})

        return response.text
    except Exception as e:
        st.error(f"Error getting response from Gemini: {str(e)}") # Remove emoji
        # Do NOT append user question to history here, it's already added before the call
        return None

def main():
    st.title("ConstructAI: Document Chatbot") # Remove emojis
    
    # Initialize services and session state
    firebase_initialized = initialize_firebase()
    gemini_initialized = initialize_gemini()
    
    if "document_content" not in st.session_state:
        st.session_state.document_content = None
    
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

    # Create tabs
    tab1, tab2 = st.tabs(["Intro", "Document Q&A"])

    with tab1:
        st.header("Welcome to ConstructAI!") # Remove emoji
        st.markdown("""
        This is your dedicated Construction AI Chatbot, designed to help you extract information and answer questions about your construction-related documents (TXT, PDF, or DOCX) using the power of Google Gemini.

        **How to use this tool:**

        1.  Navigate to the **Document Q&A** tab.
        2.  Use the file uploader to select your document.
        3.  Once your document is processed, you can start typing questions in the chat box.
        4.  ConstructAI will analyze the document content and provide relevant answers.
        5.  Feel free to ask follow-up questions to delve deeper into the document.

        """
)

    with tab2:
        if firebase_initialized and gemini_initialized:
            st.success("Services initialized and ready!") # Remove emoji and simplify text
            
            # File upload section
            st.header("Upload Your Document") # Remove emoji and simplify text
            uploaded_file = st.file_uploader("Choose a file", type=['txt', 'pdf', 'docx'])
            
            if uploaded_file is not None:
                # Process the uploaded file if it's a new file or session is reset
                if st.session_state.document_content is None or st.session_state.uploaded_file_name != uploaded_file.name:
                    st.session_state.uploaded_file_name = uploaded_file.name
                    
                    with tempfile.NamedTemporaryFile(delete=False, suffix=Path(uploaded_file.name).suffix) as tmp_file:
                        tmp_file.write(uploaded_file.getvalue())
                        tmp_file_path = tmp_file.name
                    
                    # Extract text from the file
                    file_content = extract_text_from_file(tmp_file_path, Path(uploaded_file.name).suffix)
                    
                    if file_content:
                        st.session_state.document_content = file_content
                        # Upload to Firebase
                        with st.spinner("Uploading file to Firebase Storage..."): # Simplify spinner text and remove emoji
                            file_url = upload_to_firebase(tmp_file_path, uploaded_file.name)
                        
                        if file_url:
                            st.success(f"Document loaded successfully!") # Changed text and removed emoji
                            st.session_state.chat_history = [] # Reset chat history for new document
                            st.session_state.chat = genai.GenerativeModel('gemini-1.5-flash').start_chat(history=[]) # Start new chat for new document
                        else:
                            st.error("Failed to upload file to Firebase.") # Remove emoji
                            st.session_state.document_content = None # Clear content if upload fails
                    else:
                        st.error("Failed to extract text from the document.") # Remove emoji
                        st.session_state.document_content = None
                        
                    # Clean up temporary file
                    os.unlink(tmp_file_path)

            # Q&A Section
            if st.session_state.document_content:
                st.header("Chat about your Document") # Remove emoji
                
                # Display chat history
                for message in st.session_state.chat_history:
                     with st.chat_message(message["role"]):
                        st.write(message["content"])

                # Chat input
                question = st.chat_input("Ask a question about the document...")
                
                if question:
                    # Add user question to chat history immediately
                    st.session_state.chat_history.append({"role": "User", "content": question})
                    # Rerun to display user message and trigger response generation
                    st.rerun()

                # Process the last user question if available and awaiting response
                # Check if the last message is a user message and the one before it is *not* a user message (to prevent double processing)
                if st.session_state.chat_history and st.session_state.chat_history[-1]["role"] == "User" and (len(st.session_state.chat_history) == 1 or st.session_state.chat_history[-2]["role"] != "User"):
                     with st.spinner("Generating response..."): # Remove emoji
                        # Pass chat history excluding the latest user question to the get_qa_response function
                        answer = get_qa_response(st.session_state.chat_history[-1]["content"], st.session_state.document_content, st.session_state.chat_history[:-1])
                        # The get_qa_response function now ONLY appends the model response to history
                        # Rerun to display the model response
                        st.rerun()



            elif uploaded_file is None:
                 st.info("Please upload a document to start the Q&A session.") # Remove emoji

        else:
            st.error("Services not ready. Check credentials and try again.") # Remove emoji

if __name__ == "__main__":
    main() 