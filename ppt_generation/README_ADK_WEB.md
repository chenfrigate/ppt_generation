# 在ADK Web中测试PPT生成智能体

本指南将帮助您在ADK Web界面中测试PPT智能体的功能，解决"No root_agent found"的问题。

## 已修复的问题

我们已经对代码进行了修改，将`root_agent`从直接使用`LiteLlm`类改为使用`Agent`类，使其符合ADK Web的期望结构：

```python
# 之前的代码
oot_agent = LiteLlm(
    model="DeepSeek-R1",
    description="具有自主规划和记忆能力的演示文稿生成助手...",
    tools=[...],
    tool_context=None,
)

# 修改后的代码
root_agent = Agent(
    model=LiteLlm(model="DeepSeek-R1"),
    name="ppt_agent",
    description="具有自主规划和记忆能力的演示文稿生成助手...",
    instruction=ROOT_AGENT_INSTR,
    tools=[...],
    tool_context=None,
)
```

## 启动ADK Web服务器

### 方法一：使用启动脚本

1. 确保脚本具有执行权限：
   ```bash
   chmod +x run_adk_web.sh
   ```

2. 运行脚本启动ADK Web服务器：
   ```bash
   ./run_adk_web.sh
   ```

### 方法二：手动运行命令

在项目根目录下执行以下命令：
```bash
adk web --port 8080 ppt_generation
```

## 测试提示语示例

启动ADK Web服务器后，您可以在Web界面的对话框中输入以下提示语进行测试：

1. **基础测试**：
   ```
   为人工智能在医疗领域的应用创建一个5页的PPT演示文稿
   ```

2. **详细需求**：
   ```
   请生成一份关于人工智能在医疗领域应用的PPT，包含以下内容：
   - 封面：标题、副标题
   - 目录：列出主要章节
   - 背景介绍：AI医疗的发展背景
   - 应用场景：AI在诊断中的应用
   - 总结：主要观点总结
   ```

3. **特定主题**：
   ```
   创建一份关于AI辅助诊断系统的PPT演示文稿，需要包含技术原理、实际案例和未来展望
   ```

## 注意事项

1. 确保`.env`文件中包含必要的环境变量
2. 生成的PPT文件将保存在`outputs`目录下
3. 如果需要修改智能体的行为，可以编辑`prompt.py`中的`ROOT_AGENT_INSTR`变量

## 故障排除

如果遇到问题，请检查以下几点：

1. 确保所有依赖已正确安装
2. 检查项目结构是否符合ADK的要求
3. 查看控制台输出以获取详细错误信息

如有其他问题，请参考ADK官方文档或联系技术支持。