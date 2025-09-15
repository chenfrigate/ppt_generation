# travel_concierge/tools/duckduckgo_tool.py

from duckduckgo_search import DDGS
from typing import Dict, Any

def duckduckgo_tool(query: str, max_results: int = 5) -> Dict[str, Any]:
    """
    使用 DuckDuckGo 进行网页搜索，返回搜索结果列表。

    Args:
        query: 搜索关键词，直接由 LLM 传入。
        max_results: 最多返回多少条结果。

    Returns:
        dict: 包含 'results' 列表或 'error' 信息的字典。
    """
    if not query:
        return {"error": "No query provided"}

    try:
        with DDGS() as ddgs:
            hits = list(ddgs.text(query, max_results=max_results))
    except Exception as e:
        return {"error": f"搜索失败：{e}"}

    formatted = [
        {"title": item.get("title"), "link": item.get("href"), "snippet": item.get("body")}
        for item in hits
    ]
    return {"results": formatted}
