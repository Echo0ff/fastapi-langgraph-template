# 初始化tools模块，并导出所有可用的工具供Agent使用。

from langchain_core.tools.base import BaseTool

from .duckduckgo_search import duckduckgo_search_tool

tools: list[BaseTool] = [duckduckgo_search_tool]
