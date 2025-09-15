#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""测试PPT智能体的记忆和自主规划能力"""

import sys
import os
from google.adk.sessions.session import Session
from google.adk.sessions.state import State

# 添加当前目录到Python路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# 导入根智能体
from root_agent import root_agent


def test_memory_and_planning():
    """测试智能体的记忆和自主规划能力"""
    print("开始测试PPT智能体的记忆和自主规划能力...")
    
    # 创建一个新的会话和状态
    session = Session(state=State())
    
    # 模拟用户请求生成PPT
    user_request = """请根据以下内容生成一份PPT演示文稿：
    主题：人工智能在医疗领域的应用
    内容结构：
    1. 封面：标题、副标题
    2. 目录：列出主要章节
    3. 背景介绍：AI医疗的发展背景
    4. 应用场景：AI在诊断、治疗方案等方面的应用
    5. 技术架构：主要技术栈和架构图
    6. 案例分析：实际应用案例
    7. 挑战与展望：面临的挑战和未来发展方向
    8. 总结：主要观点总结
    """
    
    try:
        # 调用智能体处理请求
        print(f"\n发送用户请求:\n{user_request}\n")
        print("等待智能体响应...")
        
        response = root_agent.invoke(user_request, session=session)
        
        # 打印智能体响应
        print(f"\n智能体响应:\n{response}\n")
        
        # 打印会话状态，验证记忆功能
        print("\n会话状态（验证记忆功能）:")
        for key, value in session.state.items():
            print(f"  {key}: {value}")
        
        print("\n记忆和自主规划功能测试完成！")
        
    except Exception as e:
        print(f"\n测试过程中出错: {type(e).__name__}: {str(e)}")
        return False
    
    return True


if __name__ == "__main__":
    success = test_memory_and_planning()
    sys.exit(0 if success else 1)