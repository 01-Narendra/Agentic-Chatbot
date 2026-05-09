from src.langgraphagenticai.state.state import State


class BasicChatbot:
    """
    basic chatbot implmentation
    """
    def __init__(self, model):
        self.llm = model

    def process(self, state:State)->dict:
        """
        process the input and generate a bot reposnse
        """
        print("Node process called with state:", state)
        print("Invoking LLM...")
        response = self.llm.invoke(state['messages'])
        print("LLM response:", response)
        return {"messages": response}