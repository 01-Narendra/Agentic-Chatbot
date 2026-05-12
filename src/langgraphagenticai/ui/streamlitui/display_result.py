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

        elif usecase == "Chatbot with Web":
            initial_message = {"messages": [user_message]}
            res = graph.invoke(initial_message)
            try:
                for message in res["messages"]:
                    if type(message) == HumanMessage:
                        with st.chat_message("user"):
                            st.write(message.content)
                    elif type(message) == ToolMessage:
                        with st.chat_message("ai"):
                            st.write("Tool call start")
                            st.write(message.content)
                            st.write("Tool call end")
                    elif type(message) == AIMessage and message.content:
                        with st.chat_message("assistant"):
                            st.write(message.content)
            except Exception as e:
                print(f"Error during streaming: {e}")
                st.error(f"Error during streaming: {e}")