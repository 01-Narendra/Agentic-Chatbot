# Agentic AI Chatbot

An end-to-end agentic AI chatbot built using LangGraph, Groq LLM, and Streamlit UI. This project demonstrates the implementation of an intelligent chatbot that can perform tasks like web search using tools and maintain conversational state.

## Features

- **Conversational AI**: Interactive chatbot powered by Groq's fast language models
- **Tool Integration**: Built-in web search capabilities using Tavily Search API
- **Graph-Based Architecture**: Utilizes LangGraph for managing complex conversational flows and state
- **Streamlit UI**: User-friendly web interface for easy interaction
- **Modular Design**: Clean separation of concerns with organized modules for LLMs, nodes, tools, and UI
- **Configurable Use Cases**: Support for different chatbot scenarios and workflows

## Installation

### Prerequisites

- Python 3.8 or higher
- Conda (recommended for environment management)

### Setup

1. Clone the repository:
   ```bash
   git clone https://github.com/01-Narendra/Agentic-Chatbot.git
   cd Agentic-Chatbot
   ```

2. Create and activate a conda environment:
   ```bash
   conda create -p venv python=3.9 -y
   conda activate venv/
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run:
   ```bash
   streamlit run app.py
   ```

## Project Structure

```
Agentic-Chatbot/
├── app.py                          # Main application entry point
├── requirements.txt                # Python dependencies
├── README.md                       # Project documentation
└── src/
    └── langgraphagenticai/
        ├── __init__.py
        ├── main.py                 # Main application logic
        ├── graph/
        │   ├── __init__.py
        │   └── graph_builder.py    # LangGraph setup and compilation
        ├── llms/
        │   ├── __init__.py
        │   └── groqllm.py          # Groq LLM configuration
        ├── nodes/
        │   ├── __init__.py
        │   ├── chatbot_node.py     # Basic chatbot node
        │   └── chatbot_with_tool_node.py  # Chatbot with tool integration
        ├── state/
        │   ├── __init__.py
        │   └── state.py            # Application state management
        ├── tools/
        │   ├── __init__.py
        │   └── search_tool.py      # Tavily search tool integration
        └── ui/
            ├── __init__.py
            ├── uiconfigfile.ini    # UI configuration
            ├── uiconfigfile.py     # UI config utilities
            └── streamlitui/
                ├── display_result.py  # Result display logic
                └── loadui.py          # Streamlit UI loader
```

## Try It Out

Give the Agents a try and let me know what you think!

If you find any bugs, have suggestions, or want to contribute, feel free to open an issue or submit a pull request.

## Feedback

Feedback is always welcome.  
If you have ideas for improvements or new features, please share them!

