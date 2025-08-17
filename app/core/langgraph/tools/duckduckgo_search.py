# 定义了一个允许 Agent 使用 DuckDuckGo 进行网络搜索的工具。

from langchain_community.tools import DuckDuckGoSearchResults

duckduckgo_search_tool = DuckDuckGoSearchResults(num_results=10, handle_tool_error=True)
