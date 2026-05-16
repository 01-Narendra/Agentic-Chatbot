# Agentic AI Chatbot

An end-to-end agentic AI chatbot built using LangGraph, Groq LLM, and Streamlit UI. This project demonstrates an intelligent agent architecture for conversational AI, tool-augmented search, and AI news generation.

## Features

- **Conversational AI**: Interactive chatbot powered by Groq language models
- **Web Search Integration**: Uses Tavily Search API for enhanced web-enabled responses
- **AI News Generation**: Fetches the latest AI news and generates a markdown summary for daily, weekly, or monthly AI news
- **Graph-Based Architecture**: Uses LangGraph to orchestrate multi-step agent workflows and state transitions
- **Streamlit UI**: Clean, user-friendly interface with controls for model selection, use case selection, and news fetching
- **Modular Design**: Organized modules for LLMs, nodes, tools, state, and UI

## New AI News Generation

The `AI News` use case allows users to:

- select a time frame from Daily, Weekly, or Monthly
- fetch AI news using the Tavily API
- summarize the latest AI news into markdown format using Groq LLM
- save the result to `./AINews/{frequency}_summary.md`

Example generated files:

- `AINews/daily_summary.md`
- `AINews/weekly_summary.md`
- `AINews/monthly_summary.md`

## Installation

### Prerequisites

- Python 3.8 or higher
- Conda (recommended but optional)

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

4. Run the app:
   ```bash
   streamlit run app.py
   ```

## API Keys

The app requires API keys for the selected use cases:

- `GROQ_API_KEY` for Groq LLM access
- `TAVILY_API_KEY` for web search and AI news fetching

These keys are entered directly in the Streamlit sidebar when the matching use case is selected.

## Supported Use Cases

- `Basic chatbot`
- `Chatbot with Web`
- `AI News`

## Project Structure

```
Agentic-Chatbot/
├── AINews/                         # Generated AI news summary markdown files
│   ├── daily_summary.md
│   ├── monthly_summary.md
│   └── weekly_summary.md
├── app.py                          # Main application entry point
├── requirements.txt                # Python dependencies
├── README.md                       # Project documentation
└── src/
    └── langgraphagenticai/
        ├── __init__.py
        ├── main.py                 # Main application logic and Streamlit startup
        ├── graph/
        │   ├── __init__.py
        │   └── graph_builder.py    # LangGraph workflow assembly for each use case
        ├── llms/
        │   ├── __init__.py
        │   └── groqllm.py          # Groq LLM configuration
        ├── nodes/
        │   ├── __init__.py
        │   ├── chatbot_node.py     # Basic chatbot node
        │   ├── chatbot_with_tool_node.py  # Web-search-enabled chatbot node
        │   └── ai_news_node.py     # AI news fetch, summarize, and save workflow
        ├── state/
        │   ├── __init__.py
        │   └── state.py            # Application state management
        ├── tools/
        │   ├── __init__.py
        │   └── search_tool.py      # Tavily web search tool integration
        └── ui/
            ├── __init__.py
            ├── uiconfigfile.ini    # UI configuration options
            ├── uiconfigfile.py     # UI config helper
            └── streamlitui/
                ├── display_result.py  # UI result presentation logic
                └── loadui.py          # Streamlit UI loader
```

## Usage

1. Start the app with `streamlit run app.py`
2. Choose `Groq` as the model
3. Enter your `GROQ_API_KEY`
4. Select a use case
5. If using `Chatbot with Web` or `AI News`, enter your `TAVILY_API_KEY`
6. For `AI News`, choose a time frame and click `Fetch Latest AI News`

## Contributions

If you find issues, have suggestions, or want to add new features, please open an issue or submit a pull request.

