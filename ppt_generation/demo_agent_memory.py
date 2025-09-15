#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
演示PPT智能体的自主规划和记忆能力
"""

import os
import sys
import time

# 切换到脚本所在目录
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
current_dir = os.path.dirname(os.path.abspath(__file__))
os.chdir(current_dir)



from ppt_generation.root_agent import root_agent
from ppt_generation.memory_tool import (
    create_task_list,
    update_task_status,
    set_current_task,
    get_task_progress,
    get_task_list
)
from ppt_generation.ppt_tool import create_presentation, add_slide_to_presentation


class MockToolContext:
    """模拟ToolContext类"""
    def __init__(self):
        self.state = {}


class Demo:
    """演示类"""
    
    def __init__(self):
        """初始化演示"""
        # 创建模拟的工具上下文
        self.tool_context = MockToolContext()
        
        print("\n===== PPT智能体自主规划和记忆能力演示 =====\n")
    
    def create_ppt_from_outline(self):
        """从大纲创建PPT并演示记忆功能"""
        # 模拟用户需求
        user_request = "为人工智能在医疗领域的应用创建一个5页的PPT演示文稿"
        print(f"用户需求: {user_request}\n")
        
        # 第一步: 智能体分析需求并创建任务清单
        print("[智能体思考] 分析用户需求，规划PPT结构和任务清单...")
        time.sleep(1)
        
        # 创建任务清单
        tasks = [
            {"id": "task_1", "name": "创建空白演示文稿", "status": "pending"},
            {"id": "task_2", "name": "创建封面页", "status": "pending"},
            {"id": "task_3", "name": "创建目录页", "status": "pending"},
            {"id": "task_4", "name": "创建内容页1: AI在诊断中的应用", "status": "pending"},
            {"id": "task_5", "name": "创建内容页2: AI辅助治疗方案", "status": "pending"},
            {"id": "task_6", "name": "创建总结页", "status": "pending"}
        ]
        
        # 调用记忆工具创建任务清单
        task_list_result = create_task_list(tasks, self.tool_context)
        print(f"[智能体记忆] {task_list_result}\n")
        
        # 显示当前任务清单
        print("[当前任务清单]")
        current_tasks = get_task_list(self.tool_context)
        for task in current_tasks.get("task_list", []):
            print(f"  - {task['name']}: {task['status']}")
        print()
        
        # 第二步: 执行任务 - 创建空白演示文稿
        set_current_task("task_1", self.tool_context)
        print("[正在执行] 创建空白演示文稿...")
        time.sleep(1)
        
        # 调用PPT工具创建演示文稿
        presentation_result = create_presentation()
        print(f"[执行结果] {presentation_result['message']}")
        print(f"[生成文件] {presentation_result['file']}\n")
        
        # 更新任务状态
        update_result = update_task_status("task_1", "completed", self.tool_context)
        print(f"[任务更新] {update_result['status']}\n")
        
        # 第三步: 创建封面页
        set_current_task("task_2", self.tool_context)
        print("[正在执行] 创建封面页...")
        time.sleep(1)
        
        # 封面数据
        cover_data = {
            "title": "人工智能在医疗领域的应用",
            "subtitle": "技术创新与未来展望",
            "task_id": "task_2"
        }
        
        # 添加封面页，同时自动更新任务状态
        cover_result = add_slide_to_presentation(cover_data, "cover", self.tool_context)
        print(f"[执行结果] {cover_result['message']}\n")
        
        # 第四步: 创建目录页
        set_current_task("task_3", self.tool_context)
        print("[正在执行] 创建目录页...")
        time.sleep(1)
        
        # 目录数据
        toc_data = {
            "items": ["背景介绍", "AI在诊断中的应用", "AI辅助治疗方案", "挑战与机遇", "总结展望"],
            "task_id": "task_3"
        }
        
        # 添加目录页，同时自动更新任务状态
        toc_result = add_slide_to_presentation(toc_data, "toc", self.tool_context)
        print(f"[执行结果] {toc_result['message']}\n")
        
        # 第五步: 创建内容页1
        set_current_task("task_4", self.tool_context)
        print("[正在执行] 创建内容页1: AI在诊断中的应用...")
        time.sleep(1)
        
        # 内容页1数据
        content1_data = {
            "title": "AI在诊断中的应用",
            "text": "AI技术通过深度学习算法分析医学影像，能够辅助医生发现早期病变，提高诊断准确率。\n主要应用包括：\n- 医学影像识别（X光、CT、MRI等）\n- 病理切片分析\n- 疾病风险预测",
            "left_pic": "left.png",
            "right_pic": "right.png",
            "task_id": "task_4"
        }
        
        # 添加内容页1，同时自动更新任务状态
        content1_result = add_slide_to_presentation(content1_data, "content1", self.tool_context)
        print(f"[执行结果] {content1_result['message']}\n")
        
        # 显示任务进度
        progress = get_task_progress(self.tool_context)
        print(f"[任务进度] 已完成 {progress['progress']['completed']}/{progress['progress']['total']} 个任务 ({progress['progress']['percentage']}%)\n")
        
        # 显示当前任务清单
        print("[更新后的任务清单]")
        updated_tasks = get_task_list(self.tool_context)
        for task in updated_tasks.get("task_list", []):
            status = "✓ 已完成" if task['status'] == "completed" else "○ 待完成"
            print(f"  - {task['name']}: {status}")
        print()
        
        # 总结
        print("\n===== 演示总结 =====")
        print("1. PPT智能体能够根据用户需求创建详细的任务清单")
        print("2. 在生成PPT过程中，智能体可以实时更新任务状态")
        print("3. 通过记忆功能，智能体可以追踪整体任务进度")
        print("4. 这种自主规划和记忆能力使智能体能够更有条理地完成复杂任务")
        print(f"5. 演示生成的PPT文件: {presentation_result['file']}")
        print("====================")


if __name__ == "__main__":
    # 运行演示
    demo = Demo()
    demo.create_ppt_from_outline()