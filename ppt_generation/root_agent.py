import os

from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLlm
from google.adk.tools import FunctionTool
from .ppt_tool import ppt_tool, create_presentation, add_slide_to_presentation
from .memory_tool import task_memory_tool, task_update_tool, current_task_tool, progress_tool, task_list_tool
from .prompt import ROOT_AGENT_INSTR

# 加载.env文件
def load_env():
    if os.path.exists('.env'):
        with open('.env') as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith('#'):
                    key, value = line.split('=', 1)
                    os.environ[key.strip()] = value.strip()


load_env()

# 创建新的工具实例
create_presentation_tool = FunctionTool(func=create_presentation)
add_slide_tool = FunctionTool(func=add_slide_to_presentation)

# model="openai/Qwen/Qwen3-8B",
model="openai/deepseek-ai/DeepSeek-V3"
# model="openai/THUDM/GLM-4-9B-0414"
# model="openai/deepseek-ai/DeepSeek-R1"

# 初始化Agent，符合ADK Web的期望结构
# 使用完整的模型路径格式，与travel_concierge保持一致
root_agent = Agent(
    model=LiteLlm(model=model),
    name="root_agent",
    description="具有自主规划和记忆能力的演示文稿生成助手，能够逐页创建和更新PPT，并跟踪任务进度",
    instruction=ROOT_AGENT_INSTR,
    tools=[
        ppt_tool,
        create_presentation_tool,
        add_slide_tool,
        task_memory_tool,
        task_update_tool,
        current_task_tool,
        progress_tool,
        task_list_tool
    ]
)
