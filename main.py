import requests
from langchain.chat_models import init_chat_model
from dotenv import load_dotenv
from send_email import send_email
import os

load_dotenv()

GEMINI_API_KEY=os.getenv("GEMINI_API_KEY")
NEWS_API_KEY=os.getenv("NEWS_API_KEY")

query_type="tesla"
url = ("https://newsapi.org/v2/everything?"
       f"q={query_type}&"
       "sortBy=publishedAt&language=en&apiKey="+NEWS_API_KEY
       )

request = requests.get(url)
content = request.json()
articles = content["articles"]

# AI summarize the news

llm_model = init_chat_model(
    model='gemini-2.5-flash',
    model_provider='google-genai',
    api_key=GEMINI_API_KEY,
)

prompt = f"""
 You are a news summarizer.
 Write a short paragraph analyzing those news articles.
 Add another second paragraph that tell me how they affect on stock market.
 and also add third paragraph for source links.
 Summarize the following news articles:
 
 {articles}
"""

response = llm_model.invoke(prompt)
response_str = response.content

body = "Subject: News Summary  \n\n" + response_str + "\n\n"

body = body.encode('utf-8')
send_email(message=body)