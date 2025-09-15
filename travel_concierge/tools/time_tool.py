"""Wrapper to get current time, weekday, and lunar date."""

import datetime
from typing import Dict, Any

from lunarcalendar import Converter, Solar, Lunar
from google.adk.tools import ToolContext


class TimeService:
    """Wrapper to get time info."""

    def get_time_info(self) -> Dict[str, Any]:
        """
        Get current time, weekday, and lunar date.

        Returns:
            A dictionary:
                - datetime: current time in format YYYY-MM-DD HH:MM:SS
                - weekday: e.g. "Monday"
                - lunar_date: e.g. "农历四月初一"
        """
        now = datetime.datetime.now()
        date_str = now.strftime("%Y-%m-%d %H:%M:%S")
        weekday_str = now.strftime("%A")

        lunar_date = self.get_lunar_date(now)

        return {
            "datetime": date_str,
            "weekday": weekday_str,
            "lunar_date": lunar_date,
        }

    def get_lunar_date(self, dt: datetime.datetime) -> str:
        """
        Get lunar date for a given Gregorian date.

        Args:
            dt: The datetime object.

        Returns:
            A string like "农历四月初一".
        """

        solar = Solar(dt.year, dt.month, dt.day)
        lunar: Lunar = Converter.Solar2Lunar(solar)

        # 农历月份
        lunar_months = [
            "",
            "正月", "二月", "三月", "四月", "五月", "六月",
            "七月", "八月", "九月", "十月", "冬月", "腊月"
        ]

        # 农历日期
        lunar_days = [
            "", "初一", "初二", "初三", "初四", "初五",
            "初六", "初七", "初八", "初九", "初十",
            "十一", "十二", "十三", "十四", "十五",
            "十六", "十七", "十八", "十九", "二十",
            "廿一", "廿二", "廿三", "廿四", "廿五",
            "廿六", "廿七", "廿八", "廿九", "三十"
        ]

        month_str = lunar_months[lunar.month]
        day_str = lunar_days[lunar.day]

        # 判断是否闰月
        if lunar.isleap:
            month_str = f"闰{month_str}"

        lunar_date_str = f"农历{month_str}{day_str}"

        return lunar_date_str


# 实例
time_service = TimeService()


def time_tool(key: str, tool_context: ToolContext):
    """
    Tool function for ADK, stores time info under state[key].

    Args:
        key: The state key to store the result.
        tool_context: The ADK tool context.

    Returns:
        The updated state.
    """
    info = time_service.get_time_info()

    if key not in tool_context.state:
        tool_context.state[key] = {}

    tool_context.state[key]["time_info"] = info

    return {"time_info": info}