import os 
import streamlit as st
from langchain_groq import ChatGroq


class GroqLLM:
    def __init__(self, user_controls_input):
        self.user_controls_input = user_controls_input

    def get_llm_model(self):
        try:
            groq_api_key = self.user_controls_input["GROQ_API_KEY"]
            selected_groq_model = self.user_controls_input["selected_groq_model"]

            env_api_key = os.environ.get("GROQ_API_KEY", "")
            if groq_api_key == '' and env_api_key == '':
                st.error("Please enter groq api key")
            
            llm = ChatGroq(api_key = groq_api_key, model = selected_groq_model, timeout=30)
            
        except Exception as e:
            raise ValueError(f"Error occured with exception groqllm: {e}")
        
        return llm