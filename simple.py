from langchain.chat_models import init_chat_model

GEMINI_API_KEY="AIzaSyD3edkx2yVpWMhaInW4HIxol3BjCK9OTGo"

llm_model = init_chat_model(model='gemini-2.5-flash', model_provider='google-genai', api_key=GEMINI_API_KEY)

response = llm_model.invoke('Is a pen better than a pencil?')

print(response.content)