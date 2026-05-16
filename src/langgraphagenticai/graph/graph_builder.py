from langgraph.graph import StateGraph, START, END
from src.langgraphagenticai.state.state import State
from src.langgraphagenticai.nodes.chatbot_node import BasicChatbot
from src.langgraphagenticai.tools.search_tool import get_tools, create_tool_node
from langgraph.prebuilt import tools_condition, ToolNode
from src.langgraphagenticai.nodes.chatbot_with_tool_node import ChatbotWithToolNode
from src.langgraphagenticai.nodes.ai_news_node import AINewsNode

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


    # Chatbot with web search functionality
    def chatbot_with_web_graph(self):
        """
        This method creates a chatbot graph that includes both a chatbot node and a tool node.
        """
        tools = get_tools()
        tool_node = create_tool_node(tools)

        # LLM
        llm = self.llm

        # Define the chatbot node
        obj_chatbot = ChatbotWithToolNode(llm)
        chatbot_node = obj_chatbot.create_chatbot(tools)

        # add the nodes
        self.graph_builder.add_node("chatbot", chatbot_node)
        self.graph_builder.add_node("tools", tool_node)

        # Define edges
        self.graph_builder.add_edge(START, "chatbot")
        self.graph_builder.add_conditional_edges("chatbot", tools_condition)
        self.graph_builder.add_edge("tools", "chatbot")
        self.graph_builder.add_edge("chatbot", END)


    def ai_news_graph(self):

        ai_news_node = AINewsNode(self.llm)

        # added the nodes
        self.graph_builder.add_node("fetch_news", ai_news_node.fetch_news)
        self.graph_builder.add_node("summarize_news", ai_news_node.summarize_news)
        self.graph_builder.add_node("save_result", ai_news_node.save_result)

        # added edges
        self.graph_builder.set_entry_point("fetch_news") # or you can write .add_node(START, "fetch_news")
        self.graph_builder.add_edge("fetch_news", "summarize_news")
        self.graph_builder.add_edge("summarize_news", "save_result")
        self.graph_builder.add_edge("save_result", END)


    def setup_graph(self, usecase:str):
        """
        set up the graph for selected use case
        """
        if usecase == "Basic chatbot":
            self.basic_chatbot_graph()
        elif usecase == "Chatbot with Web":
            self.chatbot_with_web_graph()
        elif usecase == "AI News":
            self.ai_news_graph()
        else:
            raise ValueError(f"Unsupported use case: {usecase}")

        return self.graph_builder.compile()