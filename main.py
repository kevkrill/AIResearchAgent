from dotenv import load_dotenv
from pydantic import BaseModel
from langchain_anthropic import ChatAnthropic
from langchain.agents import create_agent
from tools import search_tool, wiki_tool, save_tool

load_dotenv()


class ResearchResponse(BaseModel):
    topic: str
    summary: str
    sources: list[str]
    tools_used: list[str]


llm = ChatAnthropic(model="claude-sonnet-4-5", temperature=0.6)

system_prompt = """
You are a research assistant that will help generate a research paper.
Answer the user query and use necessary tools.
"""
tools = [search_tool, wiki_tool, save_tool]
agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt=system_prompt,
    response_format=ResearchResponse,
)

query = input("Enter your research query: ")
raw_response = agent.invoke({"messages": [{"role": "user", "content": query}]})

try:
    structured_response = raw_response["structured_response"]
    print(structured_response)
except Exception as e:
    print(f"Error: {e}")





