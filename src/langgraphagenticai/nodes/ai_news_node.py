from tavily import TavilyClient
from langchain_core.prompts import ChatPromptTemplate


class AINewsNode:
    def __init__(self, llm):
        """
        Initialize the AINewsNode with tavily API Key and groq
        """
        self.tavily = TavilyClient()
        self.llm = llm
        # this is used to capture various step in this file so that later we can show steps
        self.state = {}

    def fetch_news(self, state:dict)->dict:
        """
        Fetch AI news based on specified frequency

        Args:
            the state dictionary containing 'frequency'

        Returns:
            dict: updated state with 'news_data' key containing fetched news.
        """

        frequency = state['messages'][0].content.strip().lower()
        self.state['frequency'] = frequency
        time_range_map = {"daily": 'd', "weekly": 'w', "monthly": 'm', "year": 'y'}
        days_map = {"daily": 1, "weekly": 7, "monthly": 30, "year": 366}

        if frequency not in time_range_map:
            raise ValueError(f"Unsupported frequency: {frequency}")

        response = self.tavily.search(
            query = "Top Artificial Intelligence AI news India and globally",
            topic = 'news',
            time_range = time_range_map[frequency],
            include_answer = 'advanced',
            max_results = 20,
            days = days_map[frequency],
            # include_domains = ["techcrunch.com", ....] # uncomment add domains if needed
        )

        state['news_data'] = response.get('results', [])
        self.state['news_data'] = state['news_data']
        return state
    

    def summarize_news(self, state:dict)->dict:
        """
        Summarize the fetched new using LLM

        Args:
            state (dict): The state frequency containing 'new_data'

        Returns:
            dict: Updated state with 'summary' key containing the summarized news
        """

        news_item = self.state['news_data']

        prompt_template = ChatPromptTemplate.from_messages([
            (
                "system", """Summarize ai news article into markdown format. For each item include:
                - Date in **DD-MM-YYYY** format in IST timezone
                - concise sentences summary from latest news
                - sort news by date wise (latest fist)
                - Source URL as link
                Use format:
                ### [Date]
                - [Summary](URL)
                """),
                ("user", "Articles: \n{articles}")
        ])

        articles_string = "\n\n".join([
            f"Content: {item.get('content', '')} \n URL: {item.get('url', '')} \n Date: {item.get('published_date', '')}"
            for item in news_item
        ])

        response = self.llm.invoke(prompt_template.format(articles = articles_string))
        state['summary'] = response.content
        self.state['summary'] = state['summary']
        return self.state
    

    def save_result(self, state):
        frequency = self.state['frequency']
        summary = self.state['summary']
        filename = f"./AINews/{frequency}_summary.md"
        with open(filename, 'w') as f:
            f.write(f"# {frequency.capitalize()} AI News Summary \n\n")
            f.write(summary)
        
        self.state['filename'] = filename
        return self.state