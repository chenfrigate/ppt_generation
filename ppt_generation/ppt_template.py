from pptx import Presentation
from pptx.util import Pt
from pptx.dml.color import RGBColor

def get_placeholder_by_name(slide, name: str):
    """根据占位符名字取对象"""
    for ph in slide.placeholders:
        if ph.name == name:
            return ph
    return None


def create_cover_slide(prs, data: dict):
    """封面页"""
    layout = prs.slide_layouts[0]
    slide = prs.slides.add_slide(layout)

    title = get_placeholder_by_name(slide, "Content Placeholder 2")
    subtitle = get_placeholder_by_name(slide, "Content Placeholder 1")

    title.text = data.get("title", "")
    subtitle.text = data.get("subtitle", "")

    # 样式设置
    for p in title.text_frame.paragraphs:
        for run in p.runs:
            run.font.name = "微软雅黑"
            run.font.size = Pt(40)
            run.font.bold = True
            run.font.color.rgb = RGBColor(0, 0, 0)

    for p in subtitle.text_frame.paragraphs:
        for run in p.runs:
            run.font.name = "微软雅黑"
            run.font.size = Pt(20)
            run.font.bold = True
            run.font.color.rgb = RGBColor(0, 0, 0)


def create_toc_slide(prs, items: list):
    """目录页（四行）"""
    layout = prs.slide_layouts[1]
    slide = prs.slides.add_slide(layout)

    mapping = {f"Content Placeholder {i+1}": txt for i, txt in enumerate(items)}
    for ph in slide.placeholders:
        if ph.name in mapping:
            ph.text = mapping[ph.name]


def create_content_slide1(prs, data: dict):
    """内容页一：标题 + 文本 + 左右两图"""
    layout = prs.slide_layouts[2]
    slide = prs.slides.add_slide(layout)

    title = get_placeholder_by_name(slide, "Text Placeholder 3")
    content = get_placeholder_by_name(slide, "Content Placeholder 2")
    left_pic = get_placeholder_by_name(slide, "Picture Placeholder 1")
    right_pic = get_placeholder_by_name(slide, "Picture Placeholder 4")

    title.text = data.get("title", "")
    content.text = data.get("text", "")

    if "left_pic" in data:
        left_pic.insert_picture(data["left_pic"])
    if "right_pic" in data:
        right_pic.insert_picture(data["right_pic"])


def create_content_slide2(prs, data: dict):
    """内容页二：标题 + 左右两栏（每栏标题+文本+图片）"""
    layout = prs.slide_layouts[3]
    slide = prs.slides.add_slide(layout)

    title = get_placeholder_by_name(slide, "Text Placeholder 2")
    left_title = get_placeholder_by_name(slide, "Content Placeholder 1")
    left_content = get_placeholder_by_name(slide, "Content Placeholder 3")
    left_pic = get_placeholder_by_name(slide, "Picture Placeholder 4")
    right_title = get_placeholder_by_name(slide, "Content Placeholder 5")
    right_content = get_placeholder_by_name(slide, "Content Placeholder 6")
    right_pic = get_placeholder_by_name(slide, "Picture Placeholder 7")

    title.text = data.get("title", "")
    left_title.text = data.get("left_title", "")
    left_content.text = data.get("left_text", "")
    if "left_pic" in data:
        left_pic.insert_picture(data["left_pic"])

    right_title.text = data.get("right_title", "")
    right_content.text = data.get("right_text", "")
    if "right_pic" in data:
        right_pic.insert_picture(data["right_pic"])
