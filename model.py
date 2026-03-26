from crewai import Agent , Crew , Task , LLM
from langchain_google_genai import ChatGoogleGenerativeAI
model = LLM(model='gemini-2.5-pro',api_key="")
agent1 = Agent(
  role='he is worker',
  goal='he wis working under 10 years',
  backstory='he wis working under 10 years',
  llm = model
)
agent2=Agent(
    role='he is another to communicate with and he is frient to agent1',
    goal='he want to know about agent1',
    backstory='he is friend with 10 years',
    llm=model
)
task1= Task(
    agent=agent1,
    description='tell me about yourself',
    expected_output='give about details'
)
task2=Task(
    agent=agent2,
    description='he is talikng about agent1 work',
    expected_output='he list the agent1 works'
)
crew = Crew(
    agents=[agent1,agent2],
    tasks=[task1,task2],
    verbose=True
)
crew.kickoff()