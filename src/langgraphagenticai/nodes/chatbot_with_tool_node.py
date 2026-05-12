from src.langgraphagenticai.state.state import State


class ChatbotWithToolNode:
    """
    Chatbot with tool 
    """
    def __init__(self, model):
        self.llm = model

    def process(self, state:State)->dict:
        """
        Process the input state and generate the response with tool integration
        """
        user_input = state['messages'][-1] if state['messages'] else ""
        llm_reponse = self.llm.invoke([{"role": "user", "content": user_input}])

        tools_reponse = f"Tool integration for: '{user_input}'"

        return {'messages': [llm_reponse, tools_reponse]}
    
    def create_chatbot(self, tools):
        """
        Return a chatbot node function
        """
        llm_with_tools = self.llm.bind_tools(tools)

        def chatbot_node(state: State):
            """
            Chatbot logic for proceesing the input state and return llm reponse.
            """
            return {"messages": [llm_with_tools.invoke(state["messages"])]}
        
        return chatbot_node