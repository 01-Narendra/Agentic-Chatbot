import streamlit as st
from src.langgraphagenticai.ui.streamlitui.loadui import LoadUI

def load_agentic_app():
    """
    Load and run the agentic ai application with streamlit ui.
    This function initializes the UI and handle user inputs, configures the LLM model,
    set up the graph based on the selected use case, and display the output.
    """
    ui = LoadUI()
    user_input = ui.load_ui()

    if not user_input:
        st.error("Failed to load user input.")
        return
    
    user_message = st.chat_message("Enter your message here...")

