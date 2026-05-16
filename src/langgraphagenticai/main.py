import streamlit as st
from src.langgraphagenticai.ui.streamlitui.loadui import LoadUI
from src.langgraphagenticai.llms.groqllm import GroqLLM
from src.langgraphagenticai.graph.graph_builder import GraphBuilder
from src.langgraphagenticai.ui.streamlitui.display_result import DisplayResult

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
    if st.session_state.isFetchedButonClicked:
        user_message = st.session_state.time_frame
    else:
        user_message = st.chat_input("Enter your message here...")

    if user_message:
        print(f"User message received: {user_message}")
        try:
            # configure the LLM
            print("Configuring LLM...")
            obj_llm_config = GroqLLM(user_controls_input = user_input)
            model = obj_llm_config.get_llm_model()
            print(f"LLM model: {model}")

            if not model:
                st.error("Error: LLM model could not be initialized")
                return 
            
            # Initialize and set up the graph based on use case
            usecase = user_input.get('selected_usecase')
            print(f"Selected usecase: {usecase}")
            if not usecase:
                st.error("Error: No use case selected")
                return 
            
            # Graph builder
            print("Building graph...")
            graph_builder = GraphBuilder(model)
            try:
                graph = graph_builder.setup_graph(usecase)
                print("Graph compiled successfully")
                print("Calling DisplayResult...")
                DisplayResult(usecase, graph, user_message).display_result_on_ui()
            except Exception as e:
                st.error(f"Error: graph set up failed -{e}")
                return 
        
        except Exception as e:
            st.error(f"Error: {e}")
            return 
        
