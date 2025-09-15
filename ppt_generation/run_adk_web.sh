#!/bin/bash

# 启动ADK Web服务器，用于测试PPT生成智能体
# 使用方法：chmod +x run_adk_web.sh && ./run_adk_web.sh

# 切换到项目根目录
cd "$(dirname "$(dirname "$(realpath "$0")")")"

# 启动ADK Web服务器，指定端口为8080
adk web --port 8080 ppt_generation