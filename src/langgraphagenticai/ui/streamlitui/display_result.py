import streamlit as st
import json
from langchain_core.messages import HumanMessage, AIMessage, ToolMessage


class DisplayResult:
    print("DisplayResult class initialized")
    def __init__(self, usecase, graph, user_message):
        self.usecase = usecase
        self.graph = graph
        self.user_message = user_message
    
    def display_result_on_ui(self):
        
        usecase = self.usecase
        graph = self.graph
        user_message = self.user_message


        if usecase == "Basic chatbot":
            # Display user message
            print(f"User message: {user_message}")
            
            # Stream the graph
            print("Starting graph stream...")
            try:
                for event in graph.stream({'messages': ("user", user_message)}):
                    # print(f"Event received: {event}")
                    for value in event.values():
                        # print(f"Value: {value}")
                        with st.chat_message("user"):
                            st.write(user_message)
                        with st.chat_message("assistant"):
                            st.write(value["messages"].content)
            except Exception as e:
                print(f"Error during streaming: {e}")
                st.error(f"Error during streaming: {e}")