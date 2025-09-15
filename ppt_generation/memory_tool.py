#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""The 'memory' tool for PPT agent to manage task lists and track progress."""

from typing import Dict, Any, List
from google.adk.tools import FunctionTool, ToolContext

# 记忆键名常量
PPT_TASK_LIST = "ppt_task_list"
PPT_CURRENT_TASK = "ppt_current_task"
PPT_COMPLETED_TASKS = "ppt_completed_tasks"
PPT_PROGRESS = "ppt_progress"


def create_task_list(tasks: List[Dict[str, Any]], tool_context: ToolContext) -> Dict[str, Any]:
    """
    创建PPT生成任务清单
    
    Args:
        tasks: 任务列表，每个任务包含id、title、type、content等信息
        tool_context: ADK工具上下文
        
    Returns:
        包含状态和任务清单的字典
    """
    # 初始化记忆状态
    if PPT_TASK_LIST not in tool_context.state:
        tool_context.state[PPT_TASK_LIST] = []
    if PPT_COMPLETED_TASKS not in tool_context.state:
        tool_context.state[PPT_COMPLETED_TASKS] = []
    if PPT_PROGRESS not in tool_context.state:
        tool_context.state[PPT_PROGRESS] = {"total": 0, "completed": 0, "percentage": 0}
    
    # 保存任务清单
    tool_context.state[PPT_TASK_LIST] = tasks
    tool_context.state[PPT_PROGRESS]["total"] = len(tasks)
    tool_context.state[PPT_PROGRESS]["completed"] = 0
    tool_context.state[PPT_PROGRESS]["percentage"] = 0
    
    return {
        "status": "任务清单创建成功",
        "total_tasks": len(tasks),
        "task_list": tasks
    }


def update_task_status(task_id: str, status: str, tool_context: ToolContext) -> Dict[str, Any]:
    """
    更新任务状态
    
    Args:
        task_id: 任务ID
        status: 任务状态 ("completed", "in_progress", "failed", "pending")
        tool_context: ADK工具上下文
        
    Returns:
        包含状态和更新信息的字典
    """
    # 检查任务清单是否存在
    if PPT_TASK_LIST not in tool_context.state:
        return {"status": "error", "message": "任务清单不存在，请先创建任务清单"}
    
    task_list = tool_context.state[PPT_TASK_LIST]
    
    # 查找并更新任务
    updated_task = None
    for task in task_list:
        if task.get("id") == task_id:
            task["status"] = status
            updated_task = task
            break
    
    if not updated_task:
        return {"status": "error", "message": f"未找到ID为{task_id}的任务"}
    
    # 更新进度信息
    if status == "completed":
        if task_id not in tool_context.state[PPT_COMPLETED_TASKS]:
            tool_context.state[PPT_COMPLETED_TASKS].append(task_id)
            tool_context.state[PPT_PROGRESS]["completed"] += 1
        
        # 计算完成百分比
        total = tool_context.state[PPT_PROGRESS]["total"]
        completed = tool_context.state[PPT_PROGRESS]["completed"]
        tool_context.state[PPT_PROGRESS]["percentage"] = int((completed / total) * 100)
    
    return {
        "status": "任务状态更新成功",
        "task_id": task_id,
        "new_status": status,
        "progress": tool_context.state[PPT_PROGRESS]
    }


def set_current_task(task_id: str, tool_context: ToolContext) -> Dict[str, Any]:
    """
    设置当前正在执行的任务
    
    Args:
        task_id: 任务ID
        tool_context: ADK工具上下文
        
    Returns:
        包含状态信息的字典
    """
    # 检查任务清单是否存在
    if PPT_TASK_LIST not in tool_context.state:
        return {"status": "error", "message": "任务清单不存在，请先创建任务清单"}
    
    # 检查任务是否存在
    task_exists = any(task.get("id") == task_id for task in tool_context.state[PPT_TASK_LIST])
    if not task_exists:
        return {"status": "error", "message": f"未找到ID为{task_id}的任务"}
    
    # 设置当前任务
    tool_context.state[PPT_CURRENT_TASK] = task_id
    
    # 自动将当前任务状态更新为in_progress
    update_task_status(task_id, "in_progress", tool_context)
    
    return {
        "status": "当前任务设置成功",
        "current_task_id": task_id
    }


def get_task_progress(tool_context: ToolContext) -> Dict[str, Any]:
    """
    获取任务进度信息
    
    Args:
        tool_context: ADK工具上下文
        
    Returns:
        包含任务进度和状态的字典
    """
    # 检查任务清单是否存在
    if PPT_TASK_LIST not in tool_context.state:
        return {"status": "error", "message": "任务清单不存在"}
    
    # 获取当前任务信息
    current_task_info = None
    if PPT_CURRENT_TASK in tool_context.state:
        current_task_id = tool_context.state[PPT_CURRENT_TASK]
        for task in tool_context.state[PPT_TASK_LIST]:
            if task.get("id") == current_task_id:
                current_task_info = task
                break
    
    return {
        "status": "success",
        "progress": tool_context.state[PPT_PROGRESS],
        "current_task": current_task_info,
        "completed_tasks_count": len(tool_context.state[PPT_COMPLETED_TASKS]),
        "pending_tasks_count": tool_context.state[PPT_PROGRESS]["total"] - len(tool_context.state[PPT_COMPLETED_TASKS])
    }


def get_task_list(tool_context: ToolContext) -> Dict[str, Any]:
    """
    获取完整的任务清单
    
    Args:
        tool_context: ADK工具上下文
        
    Returns:
        包含任务清单的字典
    """
    # 检查任务清单是否存在
    if PPT_TASK_LIST not in tool_context.state:
        return {"status": "error", "message": "任务清单不存在"}
    
    return {
        "status": "success",
        "task_list": tool_context.state[PPT_TASK_LIST],
        "progress": tool_context.state[PPT_PROGRESS]
    }

# 创建工具实例
task_memory_tool = FunctionTool(func=create_task_list)
task_update_tool = FunctionTool(func=update_task_status)
current_task_tool = FunctionTool(func=set_current_task)
progress_tool = FunctionTool(func=get_task_progress)
task_list_tool = FunctionTool(func=get_task_list)