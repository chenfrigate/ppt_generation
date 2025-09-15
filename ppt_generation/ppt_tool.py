import os
import datetime
import os
from typing import Dict, Any, List, Optional
from pptx import Presentation
from google.adk.tools import FunctionTool, ToolContext
from .ppt_template import (
    create_cover_slide,
    create_toc_slide,
    create_content_slide1,
    create_content_slide2,
)


class PPTService:
    """PPT生成服务类"""
    
    def __init__(self):
        """初始化PPT服务"""
        self.current_presentation = None
        self.current_output_path = None

    def create_ppt_with_templates(self, content_dict: dict, output: str = None) -> str:
        """
        创建完整的PPT演示文稿
        
        Args:
            content_dict: 包含PPT所有内容的字典
            output: 输出文件路径，默认为None（自动生成带时间戳的文件名）
            
        Returns:
            生成的PPT文件路径
        """
        # 获取当前文件所在目录
        current_dir = os.path.dirname(os.path.abspath(__file__))
        template_path = os.path.join(current_dir, "可研标准-空白.pptx")
        
        os.makedirs("outputs", exist_ok=True)
        if output is None:
            timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
            output = f"outputs/ppt_{timestamp}.pptx"
        prs = Presentation(template_path)

        if "cover" in content_dict:
            create_cover_slide(prs, content_dict["cover"])

        if "toc" in content_dict:
            create_toc_slide(prs, content_dict["toc"].get("items", []))

        if "content1" in content_dict:
            create_content_slide1(prs, content_dict["content1"])

        if "content2" in content_dict:
            create_content_slide2(prs, content_dict["content2"])

        # 支持自定义幻灯片列表
        if "slides" in content_dict:
            for slide in content_dict["slides"]:
                slide_type = slide.get("type", "content1")
                if slide_type == "content1":
                    create_content_slide1(prs, slide)
                elif slide_type == "content2":
                    create_content_slide2(prs, slide)

        prs.save(output)
        return output

    def create_new_presentation(self, output: str = None) -> str:
        """
        创建一个新的PPT演示文稿
        
        Args:
            output: 输出文件路径，默认为None（自动生成带时间戳的文件名）
            
        Returns:
            生成的PPT文件路径
        """
        # 获取当前文件所在目录
        current_dir = os.path.dirname(os.path.abspath(__file__))
        template_path = os.path.join(current_dir, "可研标准-空白.pptx")
        
        os.makedirs("outputs", exist_ok=True)
        if output is None:
            timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
            output = f"outputs/ppt_{timestamp}.pptx"
            
        self.current_presentation = Presentation(template_path)
        self.current_output_path = output
        
        # 立即保存空演示文稿
        self.current_presentation.save(output)
        
        return output

    def add_slide(self, slide_data: dict, slide_type: str = "content1") -> bool:
        """
        向当前演示文稿添加一页幻灯片
        
        Args:
            slide_data: 幻灯片数据
            slide_type: 幻灯片类型 ("cover", "toc", "content1", "content2")
            
        Returns:
            是否添加成功
        """
        if not self.current_presentation:
            return False

        try:
            if slide_type == "cover":
                create_cover_slide(self.current_presentation, slide_data)
            elif slide_type == "toc":
                create_toc_slide(self.current_presentation, slide_data.get("items", []))
            elif slide_type == "content1":
                create_content_slide1(self.current_presentation, slide_data)
            elif slide_type == "content2":
                create_content_slide2(self.current_presentation, slide_data)
            else:
                # 默认使用content1类型
                create_content_slide1(self.current_presentation, slide_data)
            
            # 保存更新后的演示文稿
            self.current_presentation.save(self.current_output_path)
            return True
        except Exception as e:
            print(f"添加幻灯片时出错: {e}")
            return False

    def get_current_presentation_path(self) -> Optional[str]:
        """
        获取当前演示文稿的文件路径
        
        Returns:
            当前演示文稿的文件路径，如果不存在则返回None
        """
        return self.current_output_path


# 实例
ppt_service = PPTService()


def ppt_tool(content: dict) -> Dict[str, Any]:
    """
    调用模板函数生成完整的PPT。
    
    Args:
        content: 包含PPT内容的字典，支持以下键：
            - cover: 封面页数据，包含title和subtitle字段
            - toc: 目录页数据，包含items列表
            - content1: 内容页一数据，包含title、text、left_pic(可选)、right_pic(可选)字段
            - content2: 内容页二数据，包含title、left_title、left_text、left_pic(可选)、right_title、right_text、right_pic(可选)字段
            - slides: 自定义幻灯片列表，每项包含type("content1"或"content2")和对应类型所需的字段
            - total_slides: 可选，指定需要生成的总幻灯片数量
    
    Returns:
        包含生成文件路径的字典
    """
    # 验证总页数要求
    if "total_slides" in content:
        # 计算计划生成的幻灯片数量
        planned_slides = 0
        if "cover" in content: planned_slides += 1
        if "toc" in content: planned_slides += 1
        if "content1" in content: planned_slides += 1
        if "content2" in content: planned_slides += 1
        if "slides" in content: planned_slides += len(content["slides"])
        
        # 验证页数是否符合要求
        if planned_slides < content["total_slides"]:
            return {"status": "error", "message": 
                    f"计划生成的幻灯片数量({planned_slides})少于要求的数量({content['total_slides']})"}
    
    # 验证不同类型幻灯片的必要参数
    if "cover" in content:
        # 验证封面页必要参数
        if not isinstance(content["cover"], dict):
            return {"status": "error", "message": "封面页数据必须是字典类型"}
        if "title" not in content["cover"]:
            return {"status": "error", "message": "封面页缺少必要参数'title'"}
    
    if "toc" in content:
        # 验证目录页必要参数
        if not isinstance(content["toc"], dict):
            return {"status": "error", "message": "目录页数据必须是字典类型"}
        if "items" not in content["toc"]:
            return {"status": "error", "message": "目录页缺少必要参数'items'"}
        if not isinstance(content["toc"]["items"], list):
            return {"status": "error", "message": "目录页的'items'必须是列表类型"}
    
    if "content1" in content:
        # 验证内容页一必要参数
        if not isinstance(content["content1"], dict):
            return {"status": "error", "message": "内容页一数据必须是字典类型"}
        if "title" not in content["content1"]:
            return {"status": "error", "message": "内容页一缺少必要参数'title'"}
    
    if "content2" in content:
        # 验证内容页二必要参数
        if not isinstance(content["content2"], dict):
            return {"status": "error", "message": "内容页二数据必须是字典类型"}
        if "title" not in content["content2"]:
            return {"status": "error", "message": "内容页二缺少必要参数'title'"}
        if "left_title" not in content["content2"]:
            return {"status": "error", "message": "内容页二缺少必要参数'left_title'"}
        if "right_title" not in content["content2"]:
            return {"status": "error", "message": "内容页二缺少必要参数'right_title'"}
    
    if "slides" in content:
        # 验证自定义幻灯片列表
        if not isinstance(content["slides"], list):
            return {"status": "error", "message": "'slides'必须是列表类型"}
        for i, slide in enumerate(content["slides"]):
            if not isinstance(slide, dict):
                return {"status": "error", "message": f"幻灯片{i+1}必须是字典类型"}
            slide_type = slide.get("type", "content1")
            if slide_type == "content1" and "title" not in slide:
                return {"status": "error", "message": f"幻灯片{i+1}缺少必要参数'title'"}
            elif slide_type == "content2":
                if "title" not in slide:
                    return {"status": "error", "message": f"幻灯片{i+1}缺少必要参数'title'"}
                if "left_title" not in slide:
                    return {"status": "error", "message": f"幻灯片{i+1}缺少必要参数'left_title'"}
                if "right_title" not in slide:
                    return {"status": "error", "message": f"幻灯片{i+1}缺少必要参数'right_title'"}
    
    # 如果所有参数验证通过，创建PPT
    try:
        file_path = ppt_service.create_ppt_with_templates(content)
        return {"status": "success", "file": file_path}
    except Exception as e:
        return {"status": "error", "message": f"生成PPT时出错: {str(e)}"}


def create_presentation(output: Optional[str] = None) -> Dict[str, Any]: 
    """
    创建一个新的空PPT演示文稿
    
    Args:
        output: 可选的输出文件路径
    
    Returns:
        包含生成文件路径的字典
    """
    file_path = ppt_service.create_new_presentation(output)
    return {"file": file_path, "status": "success", "message": "演示文稿创建成功"}


def add_slide_to_presentation(slide_data: dict, slide_type: str = "content1", tool_context=None) -> Dict[str, Any]:
    """
    向当前演示文稿添加一页幻灯片
    
    Args:
        slide_data: 幻灯片数据
        slide_type: 幻灯片类型
        tool_context: 工具上下文，用于更新任务状态
    
    Returns:
        包含操作结果的字典
    """
    success = ppt_service.add_slide(slide_data, slide_type)
    
    if success:
        result = {
            "status": "success", 
            "message": f"已成功添加{slide_type}类型幻灯片",
            "presentation_path": ppt_service.get_current_presentation_path()
        }
        
        # 如果提供了工具上下文，尝试更新任务状态
        if tool_context is not None:
            # 确保slide_data是字典类型
            if isinstance(slide_data, dict):
                task_id = slide_data.get("task_id")
                if task_id:
                    try:
                        # 导入update_task_status函数
                        from .memory_tool import update_task_status
                        update_result = update_task_status(task_id, "completed", tool_context)
                        result["task_update"] = update_result
                    except Exception as e:
                        # 如果更新任务状态失败，不影响幻灯片添加的结果
                        print(f"更新任务状态时出错: {e}")
        
        return result
    else:
        return {"status": "error", "message": "添加幻灯片失败"}


# 使用FunctionTool包装ppt_tool函数，使其可以被Agent使用
ppt_tool = FunctionTool(func=ppt_tool)
