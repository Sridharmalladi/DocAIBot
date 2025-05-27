import streamlit as st
from pathlib import Path
import tempfile

class FileUploader:
    ALLOWED_EXTENSIONS = [".pdf", ".docx", ".txt", ".csv"]
    
    def render(self):
        st.subheader("Upload Documents")
        
        uploaded_file = st.file_uploader(
            "Choose a file",
            type=["pdf", "docx", "txt", "csv"],
            help="Upload PDF, DOCX, TXT, or CSV files"
        )
        
        if uploaded_file:
            try:
                # Save uploaded file temporarily
                with tempfile.NamedTemporaryFile(delete=False, suffix=Path(uploaded_file.name).suffix) as tmp_file:
                    tmp_file.write(uploaded_file.getvalue())
                    
                # Process the file
                with st.spinner("Processing document..."):
                    # Parse the file
                    from backend.file_parser import parse_file
                    content = parse_file(tmp_file.name)
                    
                    # Store in vector database
                    st.session_state.vector_store.add_document(
                        content=content,
                        metadata={
                            "filename": uploaded_file.name,
                            "user_id": st.session_state.user["uid"]
                        }
                    )
                    
                    # Upload to Firebase Storage
                    from firebase.firebase_utils import upload_file
                    upload_file(
                        tmp_file.name,
                        uploaded_file.name,
                        st.session_state.user["uid"]
                    )
                
                st.success(f"Successfully processed {uploaded_file.name}")
                
            except Exception as e:
                st.error(f"Error processing file: {str(e)}")
            finally:
                # Clean up temporary file
                Path(tmp_file.name).unlink(missing_ok=True)