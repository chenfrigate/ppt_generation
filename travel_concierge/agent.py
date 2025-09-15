from google.adk.agents import Agent
from travel_concierge.sub_agents.inspiration.agent import inspiration_agent
from travel_concierge.tools.time_tool import time_tool
from travel_concierge.tools.duckduckgo_tool import duckduckgo_tool
from travel_concierge.prompt import ROOT_AGENT_INSTR
from google.adk.models.lite_llm import LiteLlm
from dotenv import load_dotenv

load_dotenv()

# 初始化根 agent
root_agent = Agent(
    model=LiteLlm(model="openai/deepseek-ai/DeepSeek-R1"),
    name="root_agent",
    description="A Travel concierge",
    instruction=ROOT_AGENT_INSTR,
    tools=[time_tool, duckduckgo_tool],
    sub_agents=[inspiration_agent]
)

