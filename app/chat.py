import streamlit as st
from typing import List, Dict

class ChatInterface:
    def render(self):
        st.subheader("Chat with your documents")
        
        # Display chat history
        for message in st.session_state.chat_history:
            with st.chat_message(message["role"]):
                st.write(message["content"])
        
        # Chat input
        if prompt := st.chat_input("Ask a question about your documents"):
            # Add user message to chat
            st.session_state.chat_history.append({
                "role": "user",
                "content": prompt
            })
            
            # Get response from RAG
            try:
                response = st.session_state.rag.generate_response(prompt)
                
                # Add assistant response to chat
                st.session_state.chat_history.append({
                    "role": "assistant",
                    "content": response
                })
                
                st.rerun()
            except Exception as e:
                st.error(f"Error generating response: {str(e)}")