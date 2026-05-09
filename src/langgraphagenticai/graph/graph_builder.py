from langgraph.graph import StateGraph, START, END
from src.langgraphagenticai.state.state import State
from src.langgraphagenticai.nodes.chatbot_node import BasicChatbot

class GraphBuilder:
    def __init__(self, model):
        self.llm = model
        self.graph_builder = StateGraph(State)

    # Chatbot Node functionality
    def basic_chatbot_graph(self):

        self.basic_chatbot = BasicChatbot(self.llm)

        self.graph_builder.add_node("chatbot", self.basic_chatbot.process)
        self.graph_builder.add_edge(START, "chatbot")
        self.graph_builder.add_edge("chatbot", END)

    def setup_graph(self, usecase:str):
        """
        set up the graph for selected use case
        """
        if usecase == "Basic chatbot":
            self.basic_chatbot_graph()
        else:
            raise ValueError(f"Unsupported use case: {usecase}")

        return self.graph_builder.compile()