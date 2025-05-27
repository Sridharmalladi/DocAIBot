import google.generativeai as genai
import streamlit as st
from typing import List, Dict

class GeminiRAG:
    def __init__(self):
        # Configure Gemini API
        genai.configure(api_key=st.secrets["GEMINI_API_KEY"])
        self.model = genai.GenerativeModel('gemini-1.5-pro')
    
    def generate_response(self, query: str) -> str:
        """Generate a response using RAG with Gemini."""
        # Get relevant chunks from vector store
        relevant_chunks = st.session_state.vector_store.search(
            query=query,
            user_id=st.session_state.user["uid"]
        )
        
        # Construct prompt
        context = "\n\n".join([chunk["content"] for chunk in relevant_chunks])
        
        prompt = f"""Based on the following context, please answer the question.
        If you cannot answer the question based on the context, say so.

        Context:
        {context}

        Question: {query}

        Answer:"""
        
        # Generate response
        response = self.model.generate_content(prompt)
        
        return response.text