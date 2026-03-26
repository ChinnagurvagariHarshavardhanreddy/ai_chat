from langchain_core.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
chat = ChatGoogleGenerativeAI(
    model="gemini-3-pro-preview",
        api_key=""
)
prompt = PromptTemplate.from_template(
    
)
llm=prompt | chat
print(llm.invoke({'tirupati'}))