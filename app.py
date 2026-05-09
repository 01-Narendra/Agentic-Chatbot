import os
import warnings
import logging

os.environ["TRANSFORMERS_VERBOSITY"] = "error"

warnings.filterwarnings("ignore")

logging.getLogger("transformers").setLevel(logging.ERROR)
from src.langgraphagenticai.main import load_agentic_app


if __name__ == "__main__":
    load_agentic_app()